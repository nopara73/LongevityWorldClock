/* Optional acceleration for the single-curve weighted logistic loss.
 * The histogram only gives a starting value. Evaluate the final derivatives
 * on every original difference, without binning. */
#include <math.h>
#include <stdint.h>
#ifdef _WIN32
__declspec(dllexport)
#endif
void gradient(int64_t n, const int32_t *i, const int32_t *j, const double *w,
              const double *v, double beta, double *sums, double *hist, int bins) {
    double g=0,h=0,total=0;
    for(int64_t k=0;k<n;k++){
        double d=v[i[k]]-v[j[k]], x=fabs(d), mass=w[k]*x;
        total+=mass;
        if(bins) {
            hist[(int)(x*beta+.5)]+=mass;
            if(d<0) g+=mass;
        } else {
            double z=exp(-beta*x), p=z/(1+z);
            g+=mass*((d<0)-p);
            h+=mass*x*p*(1-p);
        }
    }
    sums[0]=g;sums[1]=h;sums[2]=total;
}
