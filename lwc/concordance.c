#include <stdint.h>
#ifdef _WIN32
__declspec(dllexport)
#endif
double exact_mass(int64_t n,const int32_t* i,const int32_t* j,const double* w,const double* x){
    double a0=0.,a1=0.,a2=0.,a3=0.;
    int64_t t=0;
    for (;t+3<n;t+=4){
        #define COR(k) (w[t+k]*(0.5*(x[i[t+k]]>x[j[t+k]])+0.5*(x[i[t+k]]>=x[j[t+k]])))
        a0+=COR(0);a1+=COR(1);a2+=COR(2);a3+=COR(3);
    }
    for(;t<n;t++) a0+=COR(0);
    return a0+a1+a2+a3;
}
