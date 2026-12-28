#include <cmath>
#include <algorithm>

// p[i] is oriented i -> i+1. Both endpoints see opposite fluxes.
extern "C" void diffuse(double *a, int rate, int ticks, const double *input,
                        double *trace, bool write) {
    double *h=a+96, *p=h+96;
    double flux[96];
    for(int t=0;t<ticks;t++){
        for(int i=0;i<96;i++){
            int j=(i+1)%96;
            flux[i]=4*(a[i]-a[j])+2*std::tanh(p[i])*(a[i]+a[j]);
            if(write) p[i]+=(h[i]*a[j]-h[j]*a[i])/rate;
        }
        for(int i=0;i<96;i++){
            double drive=(input && i%24==0) ? input[4*t+i/24] : 0.;
            h[i]+=(a[i]-h[i])/(12*rate);
            a[i]+=(drive-a[i]/80+flux[(i+95)%96]-flux[i])/rate;
        }
        if(trace) for(int j=0;j<4;j++) trace[4*t+j]=a[24*j];
    }
}
