// Default tick = 1/3 ms. Queue only occupied sites. Channel index = 2*speed + direction.
#include <cmath>
#include <vector>
#include <algorithm>
// Keep the order aligned with experiment.simulate.
enum Model { Original, Signed, Equal, Single, Polarity, Band, Scaled,
             BandRead, ScaledRead, Matched, Adaptive, Spread, Absolute };

struct Site {
    double a[4]{};
    bool queued = false;
};
extern "C" int run_windows(double *m, int n, const int *times, const int *sites,
                   const double *amp, int end, double *trace, int start,
                   int rate, const int *delays, double loss, int mode, int size, int stride,
                   const int *watch, int count, double *samples, double *centre, double *dispersion) {
    // At most 1.05 ms per hop, with an extra slot to avoid aliasing.
    const int slots = rate + (rate+19)/20 + 1;
    std::vector<Site> q(slots*size);
    std::vector<std::vector<int>> active(slots);
    auto matches=[](double slow,double weight) {
        return weight>0 && std::abs(slow-weight)<=.12*weight;
    };
    const bool erasing = mode >= Polarity;
    const bool signed_memory = mode == Signed || erasing;
    const bool band = mode == Band || mode == BandRead;
    const bool scaled = mode == Scaled || mode == ScaledRead || mode == Matched;
    const bool read_window = mode == BandRead || mode == ScaledRead;
    auto accepts=[&](int x,double amplitude) {
        if (mode==Absolute)
            return centre[x]>0 && std::abs(amplitude-centre[x])<=2*dispersion[x]+1e-14;
        if (mode==Spread)
            return centre[x]>0 && std::abs(amplitude-centre[x])<=2*std::sqrt(dispersion[x])+1e-14;
        return matches(amplitude,centre[x]);
    };
    int pending=0;
    auto add = [&](int t,int x,int c,double v) {
        auto &s=q[(t%slots)*size+x];
        if (!s.queued) {
            active[t%slots].push_back(x);
            s.queued=true;
            ++pending;
        }
        s.a[c]+=v;
    };
    int last=-1;
    for(int t=0,i=0;t<end;t++) {
        if(!pending && i==n) break;
        if(!pending && times[i]>t) t=times[i];
        if(t>=end) break;
        while(i<n && times[i]==t) {
            for(int c=0;c<(mode==Single ? 2 : 4);c++) add(t,sites[i],c,amp[i]);
            ++i;
        }
        for(int x:active[t%slots]) {
            --pending;
            last=t;
            Site &s=q[(t%slots)*size+x];
            // The apparatus records arrivals before any transmission or writing.
            for (int j=0;j<count;j++) if (watch[j]==x) {
                double *out=samples+(6+(centre!=nullptr)+(dispersion!=nullptr))*(t*count+j);
                std::copy(s.a,s.a+4,out);
                std::copy(m+2*x,m+2*x+2,out+4);
                if (centre) out[6]=centre[x];
                if (dispersion) out[7]=dispersion[x];
            }
            for(int d=0;d<2;d++) {
                double &w=m[2*x+d], slow=s.a[d], fast=s.a[2+d];
                if(trace && t>=start && x%stride==0)
                    trace[(t-start)*(size/stride)+x/stride]+=slow+std::abs(fast);
                int y=(x+(d?size-1:1))%size;
                int edge = d ? y : x;
                bool read=mode==Matched ? matches(slow,w) : !read_window || (slow>=.485 && slow<=.615);
                if (mode>=Adaptive) read=accepts(x,slow);
                double v=slow*(.96+(read ? .04*w : 0));
                if(v>=.2) add(t+delays[2*edge],y,d,v);
                // A well established coincidence can reverse the fast signal's polarity.
                if (erasing && fast>0 && slow==0 && s.a[1-d]>0 &&
                    (mode==Matched ? matches(s.a[1-d],m[2*x+1-d]) : m[2*x+1-d]>.5)) {
                    fast=scaled ? -std::min(2.,.225/(s.a[1-d]*s.a[1-d])) : -1.;
                    if (mode>=Adaptive) fast=-std::min(2.,.5/centre[x]);
                }
                if(.96*std::abs(fast)>=.2) add(t+delays[2*edge+1],y,2+d,.96*fast);
                if (signed_memory) continue; // update the shared signed state once below
                if (loss == 0) {
                    w+=(1-w)*(-std::expm1(-slow*s.a[(mode==Single ? 1 : 3)-d]/(8*rate)));
                } else if (slow > 0) {
                    double write=s.a[3-d]/8;
                    double k=write+loss;
                    w+=(write/k-w)*(-std::expm1(-slow*k/rate));
                }
            }
            if (signed_memory) {
                const double u=s.a[0]*std::max(0.,s.a[3])/8;
                const double v=s.a[1]*std::max(0.,s.a[2])/8;
                if (erasing) {
                    for (int d=0;d<2;d++) {
                        const double power=-s.a[2+d];
                        if (power<=0) continue;
                        if (band && (power<.26 || power>.33)) continue;
                        if (scaled && (power<.2 || power>.255)) continue;
                        if (mode>=Adaptive && !accepts(x,2*power)) continue;
                        m[2*x+d]*=std::exp(-power/(8*rate));
                    }
                }
                if (u+v>0) {
                    double w=m[2*x]-m[2*x+1];
                    const double net=mode==Matched ? u*std::min(s.a[0],1.)-v*std::min(s.a[1],1.) : u-v;
                    w+=(net/(u+v)-w)*(-std::expm1(-(u+v)/rate));
                    if (mode>=Adaptive) {
                        const int d=w<0;
                        const double confidence=std::abs(w);
                        if (confidence>m[2*x+d]) {
                            const double fraction=1-m[2*x+d]/confidence;
                            const double delta=s.a[d]-centre[x];
                            if (mode==Absolute)
                                dispersion[x]=(1-fraction)*(dispersion[x]+fraction*std::abs(delta));
                            else if (dispersion)
                                dispersion[x]=(1-fraction)*(dispersion[x]+fraction*delta*delta);
                            centre[x]+=fraction*delta;
                        }
                    }
                    m[2*x]=std::max(w,0.);
                    m[2*x+1]=std::max(-w,0.);
                }
            }
            s={};
        }
        active[t%slots].clear();

    }
    return pending ? end : last;
}
