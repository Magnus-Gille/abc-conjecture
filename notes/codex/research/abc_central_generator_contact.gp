\\ PARI/GP 2.17.2. Low-degree exact certificate for the exponent 3/7.
\\ gp -q -f abc_central_generator_contact.gp
K = nfinit(y^2-2);
r = Mod(y,y^2-2);
f = x^4+(-16+8*r)*x^2+16-8*r;
jac = deriv(f,x);
order = 4;

\\ The coefficient of t^(k-i) in the kth triangular generator is
\\ binomial(floor(k/2),i)*f^(ceil(k/2)-i)*jac^i.
residual(degree, exponent) = {
  my(coeffs=vector(order+1), result=List(), divisor, qr);
  coeffs[1+exponent] = x^degree;
  forstep(k=order,1,-1,
    divisor = f^((k+1)\2);
    qr = divrem(coeffs[1+k],divisor);
    for(i=0,poldegree(divisor)-1,listput(result,polcoef(qr[2],i,x)));
    for(i=0,k\2,
      coeffs[1+k-i] -= qr[1]*binomial(k\2,i)*f^((k+1)\2-i)*jac^i
    )
  );
  Vec(result)~
};

mons = List(); for(l=1,order,for(i=0,(7*l)\3,listput(mons,[i,l])));
mons = Vec(mons);
M = Mat(vector(#mons,i,residual(mons[i][1],mons[i][2])));
ker = matker(M);
if(matsize(M)!=[24,26] || matsize(ker)!=[26,2] || M*ker!=0,error("kernel"));
forms = vector(2,k,sum(i=1,#mons,ker[i,k]*x^mons[i][1]*t^mons[i][2]));

\\ Each embedding of a+b*sqrt(2) is bounded by |a|+2|b|.
\\ Here c >= 2^21 and |x| <= c^(3/7)/32, |t| <= 2/c.
check_bound(k) = {
  my(bound=0,degree,exponent,val,a,b);
  for(i=1,#mons,
    degree=mons[i][1]; exponent=mons[i][2]; val=lift(ker[i,k]);
    a=polcoef(val,0,y); b=polcoef(val,1,y);
    if(denominator(a)!=1 || denominator(b)!=1,error("coefficient denominator"));
    if(3*degree>7*exponent,error("support"));
    bound += (abs(a)+2*abs(b))*2^exponent*2^(9*degree-21*exponent)/32^degree
  );
  if(bound>=1,error("archimedean bound"));
  print("embedding bound ",k,": ",bound*1.)
};
for(k=1,2,check_bound(k));

res = polresultant(forms[1]/t,forms[2]/t,t);
expected = (x-(6-3*r))*(x+(6-3*r))*f^8;
if(poldegree(res,x)!=34 || res!=pollead(res,x)*expected,error("resultant"));
if(matsize(nffactor(K,f))!=[1,2],error("quartic reducible"));
if(norm(subst(f,x,6-3*r))!=-2032,error("exceptional norm"));
print("24 x 26, nullity 2. Resultant and exceptional norm -2032 verified.");
\\ Check the two poles in six concrete common-c fibers, using c=7.
coeffs(m) = {
  my(v=vector(m+1),q);
  for(i=0,m\2,v[1+m-i]=binomial(m\2,i)*f^(m\2-i)*jac^i);
  forstep(l=m-1,1,-1,
    q=v[1+l]\f^((l+1)\2);
    for(i=0,l\2,v[1+l-i]-=q*binomial(l\2,i)*f^((l+1)\2-i)*jac^i)
  );
  v
};
forstep(m=2,12,2,v=coeffs(m); c0=7; a=sum(l=1,m,v[l+1]*(c0-x)^(m-l)); b=(c0-x)^m; if(poldegree(a,x)!=2*m || gcd(a,b)!=1 || pollead(a,x)!=1-2*m,error("poles"));print([m,poldegree(a,x),poldegree(b,x)]));
quit(0)
