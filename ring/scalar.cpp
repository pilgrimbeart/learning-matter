#include <algorithm>
#include <cmath>

// State rows are activity, trace and sensitivity. Input and readout are external.
extern "C" void evolve(double *a, int rate, int ticks, const double *input, double *trace) {
    double *h=a+96, *m=h+96;
    double next[96];
    for(int t=0;t<ticks;t++){
        for(int i=0;i<96;i++){
            double b=std::max(a[(i+95)%96], a[(i+1)%96]);
            double drive=(input && i%24==0) ? input[4*t+i/24] : 0.;
            double delta=(std::max(drive,(.99+.01*m[i])*b-.002)-a[i])/rate;
            m[i]+=(1-m[i])*h[i]*std::max(0.,delta);
            h[i]+=(a[i]-h[i])/(12*rate);
            next[i]=a[i]+delta;
        }
        std::copy(next,next+96,a);
        if(trace) for(int j=0;j<4;j++) trace[4*t+j]=a[24*j];
    }
}
