\\ PARI/GP 2.17.2. The main calculation needs no external GP files.
\\ gp -q -f abc_octic_least_kernel_elliptic.gp
D = 2371777;
qa=D; qb=-32*D; qc=160*D; qd=-256*D; qe=128*D;
ii=12*qa*qe-3*qb*qd+qc^2;
jj=72*qa*qc*qe+9*qb*qc*qd-27*qa*qd^2-27*qb^2*qe-2*qc^3;
E=ellminimalmodel(ellinit([-27*ii,-27*jj]));
if(E[1..5]!=[0,1,0,-18751087125763,27672329766452830977],error("minimal model"));
rr=ellrank(E,3); if(rr[1..2]!=[1,1],error("rational rank"));
print("rank output = ",rr); print("conductor = ",ellglobalred(E)[1],", torsion = ",elltors(E));

r=Mod(y,y^2-2); m=1633+384*r; aa=-16+8*r; bb=16-8*r;
Ec=[0,m*aa,0,m^2*bb,0]; P=[49*m,7*m^2];
if(!ellisoncurve(ellinit(Ec,nfinit(y^2-2)),P),error("quadratic-field point"));
ord17(root) = {
  my(s=Mod(root,17),dt=1633+384*s,Et);
  Et=ellinit([0,(-16+8*s)*dt,0,(16-8*s)*dt^2,0]);
  if(Et.disc==0,error("bad reduction"));
  ellorder(Et,[49*dt,7*dt^2])
};
if([ord17(6),ord17(11)]!=[8,10],error("reduction orders"));
print("Point orders at both places over 17 = ",[ord17(6),ord17(11)]);
\\ Quartic-field cubic twist, marked point and non-independent second point.
g=x^4-32*x^3+160*x^2-256*x+128;
L=nfinit(subst(g,x,y)); ell=Mod(y,L.pol);
cu=g\(x-ell); d=subst(cu,x,49);
coeff=[0,polcoef(cu,2)*d,0,polcoef(cu,1)*d^2,polcoef(cu,0)*d^3];
Eq=ellinit(coeff,L); pt=[49*d,d^2]; roots17=polrootsmod(g,17);
order_at(z)={
  my(red=ellinit(apply(t->subst(lift(t),y,z),coeff)));
  if(red.disc==0,error("bad quartic-field reduction"));
  ellorder(red,apply(t->subst(lift(t),y,z),pt))
};
orders17=apply(order_at,roots17);
if(Vec(orders17)!=[6,10,8,3],error("quartic-field orders"));
print("Quartic-field point orders at 17 = ",orders17);
other=[1094707/8*ell^3-4179459*ell^2+15816455*ell-11961416,-152271942*ell^3+4651780500*ell^2-17614635776*ell+13407328288];
if(!ellisoncurve(Eq,other) || ellmul(Eq,ellsub(Eq,other,pt),2)!=[0],error("torsion translate"));
quit(0)
