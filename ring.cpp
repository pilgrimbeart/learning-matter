// One tick = 1/3 ms. Queue only occupied sites. Channel index = 2*speed + direction.
#include <cmath>
#include <vector>
#include <algorithm>
struct Site {
    double a[4]{};
    bool queued = false;
};
extern "C" int run(double *m, int n, const int *times, const int *sites,
                   const double *amp, int end, double *trace, int start) {
    Site q[4][96]{};
    std::vector<int> active[4];
    auto add = [&](int t,int x,int c,double v) {
        auto &s=q[t%4][x];
        if (!s.queued) {
            active[t%4].push_back(x);
            s.queued=true;
        }
        s.a[c]+=v;
    };
    int last=-1, pending=0;
    for(int t=0,i=0;t<end;t++) {
        if(!pending && i==n) break;
        if(!pending && times[i]>t) t=times[i];
        if(t>=end) break;
        while(i<n && times[i]==t) {
            for(int c=0;c<4;c++) add(t,sites[i],c,amp[i]);
            ++i;
        }
        for(int x:active[t%4]) {
            last=t;
            Site &s=q[t%4][x];
            for(int d=0;d<2;d++) {
                double &w=m[2*x+d], slow=s.a[d], fast=s.a[2+d];
                if(trace && t>=start && x%24==0)
                    trace[(t-start)*4+x/24]+=slow+fast;
                int y=(x+(d?95:1))%96;
                double v=slow*(.96+.04*w);
                if(v>=.2) add(t+3,y,d,v);
                if(.96*fast>=.2) add(t+1,y,2+d,.96*fast);
                w+=(1-w)*(-std::expm1(-slow*s.a[3-d]/24));
            }
            s={};
        }
        active[t%4].clear();
        pending=0;
        for(auto &a:active) pending+=a.size();
    }
    return pending ? end : last;
}
