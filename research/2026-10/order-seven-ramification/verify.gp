\\ u satisfies u^2 + u^-2 = 9. PARI works in Q[x]/(x^4-9x^2+1).
check_order_seven() = {
  my(P,u,K,L,aboveK,aboveL);
  P = x^4 - 9*x^2 + 1;
  u = Mod(x, P);
  if (!polisirreducible(P), error("quartic is reducible"));
  if ((u+1/u)^2 != 11 || (u-1/u)^2 != 7, error("quadratic generators"));
  if ((2*u^2-9)^2 != 77, error("base field generator"));
  K = nfinit(x^2-77);
  L = nfinit(P);
  if (K.disc != 77 || L.disc != 94864, error("field discriminants"));
  if (L.disc / K.disc^2 != 16, error("relative discriminant norm"));
  aboveK = idealprimedec(K,2);
  aboveL = idealprimedec(L,2);
  if (#aboveK != 1 || aboveK[1].e != 1 || aboveK[1].f != 2, error("base field at 2"));
  if (#aboveL != 1 || aboveL[1].e != 2 || aboveL[1].f != 2, error("quartic field at 2"));
  print("Relative discriminant norm 16. Ramification indices over 2 are 1 and 2.");
};
iferr(check_order_seven(), E, print(E); quit(1));
quit(0);
