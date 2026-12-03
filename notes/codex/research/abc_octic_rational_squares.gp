\\ Run with PARI/GP 2.17 or later: gp -q -f abc_octic_rational_squares.gp
h=x^8-32*x^6+160*x^4-256*x^2+128;
K=nfinit(y^2-2);s=Mod(y,y^2-2);u=1+s;C=16-8*s;B=-C;
f=x^4+B*x^2+C; fb=x^4+(-16-8*s)*x^2+16+8*s;
check(ok,msg)=if(!ok,error(msg));
check(f*fb==h,"norm quartic");
check(C==s^7/u && -2*B==s^9/u && B^2-4*C==s^11/u^3,"isogeny coefficients");
E=ellinit([0,B,0,C,0],K);Ep=ellinit([0,-2*B,0,B^2-4*C,0],K);P=[1,1];
check(ellisoncurve(E,P) && ellisoncurve(Ep,[-4/u^2,8/u^2]),"explicit points");
pr=idealprimedec(K,3)[1]; ec=[0,B,0,C,0];E3=ellinit(vector(5,i,nfmodpr(K,ec[i],pr)));
check(E3.disc!=0 && ellorder(E3,P)==7,"good reduction and order");
Q=ellmul(E,P,7);t=-Q[1]/Q[2];
check(idealval(K,t,pr)==1 && nfmodpr(K,t/3-1-s,pr)==0,"formal direction");
Q3=ellmul(E,P,3);Q4=ellmul(E,P,4);
check(idealval(K,Q3[1]-4*s,pr)>=2 && idealval(K,Q3[2]-7-5*s,pr)>=2,"3P mod 9");
check(idealval(K,Q4[1]-6-4*s,pr)>=2 && idealval(K,Q4[2]-5-s,pr)>=2,"4P mod 9");
E0=ellinit([0,-4,0,2,0]);check(ellcard(ellinit([0,-4,0,2,0],3))==2,"two points mod 3");
check(ellrank(E0)[1..2]==[0,0],"independent rational rank");
z=4/x^2-2;check(2*h/x^8==z^4-4*z^2+2,"companion squareclass");
check(hyperellratpoints(h,100000)==[[-1,1],[-1,-1],[1,1],[1,-1]],"bounded point cross-check");
for(j=3,7,my(d=2^j,H=x^d*subst(polchebyshev(d,1,x),x,1/x));check(polisirreducible(H),"dyadic irreducibility");check(subst(H,x,1)==1 && polcoef(H,0)==2^(d-1),"dyadic values"));
g=x^4-32*x^3+160*x^2-256*x+128;xi=Mod(x,g);check((xi^2-16*xi-48)^2==1792*xi+2176 && kronecker(28,17)==-1,"rational-shift obstruction");
print("All identities, local digits and bounded cross-checks passed.");quit
