/* Each row of X is one intact permutation. For a fixed set of people,
 * age projections and survival residuals are identical in every draw.
 * Nothing involving a shuffled measurement is reused from the observed fit.
 * All arrays are contiguous. See permutations.py for construction and tests.
 */
#include <math.h>
#include <stdlib.h>
#include <stdint.h>

#ifdef __AVX512F__
#include <immintrin.h>
#endif

#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API
#endif

/* In-place order statistic. A three-way selection would do extra work for
 * continuous inputs. Hoare partition swaps equals too, including ties. */
static inline double kth(double *x, int l, int r, int k, double *buf) {
    while (l < r) {
        int i=l, j=r;
        double u=x[l], v=x[(l+r)/2], w=x[r];
        double pivot = (u < v) ? ((v<w)?v:((w<u)?u:w)) : ((u<w)?u:((w<v)?v:w));
        /* A wide partition is optional. It has the same three sets as
         * scalar selection, including the tie interval around the pivot. */
#ifdef __AVX512F__
        if (r-l>=128) {
            __m512d mid=_mm512_set1_pd(pivot);
            int t=l;
            for (; t+7<=r; t+=8) {
                __m512d a=_mm512_loadu_pd(x+t);
                __mmask8 less=_mm512_cmp_pd_mask(a,mid,_CMP_LT_OQ);
                __mmask8 more=_mm512_cmp_pd_mask(a,mid,_CMP_GT_OQ);
                _mm512_mask_compressstoreu_pd(buf+i,less,a);
                i+=__builtin_popcount(less);
                j-=__builtin_popcount(more);
                _mm512_mask_compressstoreu_pd(buf+j+1,more,a);
            }
            for (;t<=r;t++) {
                if(x[t]<pivot) buf[i++]=x[t];
                if(x[t]>pivot) buf[j--]=x[t];
            }
            for (int a=i;a<=j;a++) buf[a]=pivot;
            for (int a=l;a<=r;a++) x[a]=buf[a];
            if (k<i) r=i-1;
            else if (k>j) l=j+1;
            else return pivot;
            continue;
        }
#endif
        while (i<=j) {
            while (x[i]<pivot) ++i;
            while (x[j]>pivot) --j;
            if (i<=j) {
                double a=x[i]; x[i]=x[j]; x[j]=a;
                ++i; --j;
            }
        }
        if (k<=j) r=j;
        else if (k>=i) l=i;
        else return x[k];
    }
    return x[k];
}

static inline double quantile(double *x, int l, int r, double t, double *buf) {
    int k=(int)t;
    double a=kth(x,l,r,k,buf);
    if (k==r || t==k) return a;
    double b=x[k+1];
    for (int i=k+2;i<=r;i++) if (x[i]<b) b=x[i];
    return a+(b-a)*(t-k);
}

static inline double dot(const double *restrict a, const double *restrict b, int n) {
    double p=0, q=0, r=0, s=0;
    int i=0;
    for (;i+3<n;i+=4) {p+=a[i]*b[i]; q+=a[i+1]*b[i+1]; r+=a[i+2]*b[i+2]; s+=a[i+3]*b[i+3];}
    for (;i<n;i++) p+=a[i]*b[i];
    return (p+q)+(r+s);
}
static inline void adjust(double *restrict x, int n, const double *restrict qt, int rank) {
    double coef[5];
    for (int j=0;j<rank;j++) coef[j]=dot(x, qt+j*n, n);
    for (int j=0;j<rank;j++) {
        const double *r=qt+j*n;
        double c=coef[j];
        for (int i=0;i<n;i++) x[i]-=c*r[i];
    }
}

static inline double bend(double u, double k) {
    if (u<=0) return 0;
    if (u<=k) return u*u*u/(3*k);
    double a=u-(1+k)/3;
    if (u>=1) return a;
    double b=1-u;
    return a+b*b*b/(3*(1-k));
}

/* A single stratum's covariance is (m SUM(u u') - SUM(u) SUM(u)')/(m-1)
 * with m design units (including empty ones). For a singleton use u u'.
 * Accumulate centered products for stability. */
static inline double score(int n, const double *restrict x, const double *restrict z,
                  const double *restrict y, double yy, int strata, const int32_t *unit_end,
                  const int32_t *stratum_end, const int32_t *sizes,
                  double xx, double xz, double zz, double det) {
    double h=0,k=0, a=0,b=0,c=0;
    int i=0,j=0;
    for (int s=0;s<strata;s++) {
        int count=sizes[s], end=stratum_end[s];
        double ah=0,ak=0,aa=0,ab=0,ac=0;
        int nu=0;
        for (;j<end;j++) {
            double f=0,g=0;
            for (;i<unit_end[j];i++) { f+=x[i]*y[i]; g+=z[i]*y[i]; }
            double df=f-ah,dg=g-ak;
            ++nu;
            ah+=df/nu; ak+=dg/nu;
            aa+=df*(f-ah); ab+=df*(g-ak); ac+=dg*(g-ak);
        }
        h+=ah*nu; k+=ak*nu;
        if (count==1) {
            a+=ah*ah; b+=ah*ak; c+=ak*ak;
        } else {
            double r=(double)count/(count-1), e=(double)nu*(count-nu)/(count-1);
            a+=aa*r+e*ah*ah; b+=ab*r+e*ah*ak; c+=ac*r+e*ak*ak;
        }
    }
    double d=a*c-b*b;
    if (i!=n || !(a>0 && c>0 && d>1e-12*a*c)) return -1;
    if (zz*h*h-2*xz*h*k+xx*k*k > (1-1e-12)*yy*det) return -1;
    /* Survival may rise then fall, but may not fall then rise.
     * See shape_score in fit.py. The sign of each slope is unchanged
     * by the common, positive determinant. */
    double left=c*h-b*k, right=left+a*k-b*h;
    if (left<0 && right>0) {
        double at_left=k*k/c, at_right=(k-h)*(k-h)/(a+c-2*b);
        return at_left>at_right ? at_left : at_right;
    }
    return (c*h*h-2*b*h*k+a*k*k)/d;
}

API int scan(int rows, int width, int n, int rank, int periods, int strata,
             const double *X, const int32_t *ix, const double *qt,
             const double *Y, const double *yy, const int32_t *ue, const int32_t *se,
             const int32_t *sizes, double *out) {
    if (n<4 || rank<1 || rank>5 || n<=rank+2 || width<n || strata<1) return 1;
    double *x=malloc(sizeof(double)*n*3);
    if (!x) return 2;
    double *z=x+n, *v=z+n;
    int mid=(n-1)/2;
    for (int r=0;r<rows;r++) {
        const double *values=X+(size_t)r*width;
        double max=1e-10;
        for (int i=0;i<n;i++) { x[i]=values[ix[i]]; max=fmax(max,fabs(x[i])); }
        double lo=x[0], hi=lo;
        for(int i=0;i<n;i++){ v[i]=x[i]; lo=fmin(lo,x[i]); hi=fmax(hi,x[i]); }
        if (hi-lo<=max*1e-10) continue;
        double m=quantile(v,0,n-1,(n-1)*.5,z);
        double l=quantile(v,0,mid,(n-1)*.005,z);
        double h=quantile(v,mid,n-1,(n-1)*.995,z);
        if (m-l<=1e-10*(hi-lo) || h-m<=1e-10*(hi-lo)) continue;
        double s=1/(h-l),k=(m-l)*s, zero=bend(k,k);
        const double left=1/(3*k),right=1/(3*(1-k)),shift=(1+k)/3;
        for(int i=0;i<n;i++){
            double u=(x[i]-l)*s;
            double a=(u>0)?u:0,b=(u<1)?1-u:0;
            z[i]=((u<=k) ? a*a*a*left : (u-shift)+b*b*b*right)-zero;
            x[i]=u-k;
        }
        /* Fit the raw measurement spline jointly with the age terms. */
        adjust(x,n,qt,rank);
        adjust(z,n,qt,rank);
        double xx=0, xz=0, zz=0;
        for(int i=0;i<n;i++){ xx+=x[i]*x[i]; xz+=x[i]*z[i]; zz+=z[i]*z[i]; }
        double d=xx*zz-xz*xz;
        if (d<=1e-12*xx*zz || xx<=1e-16*n || zz<=1e-16*n) continue;
        for(int t=0;t<periods;t++) {
            out[(size_t)r*periods+t]=score(n,x,z,Y+(size_t)t*n,yy[t],strata,ue,se,sizes,xx,xz,zz,d);
        }
    }
    free(x);
    return 0;
}
