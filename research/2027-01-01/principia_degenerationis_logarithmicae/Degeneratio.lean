import Std
/-! Integral phase/chart and carry core. No analytic or arithmetic-category
    terminal guard is assumed or formalized here. -/
namespace CUCCDegeneratio

-- aggregate k contains the phase of all passive prime axes, unchanged
def chart (q t u k : Int) : Int × Int := (-t,u-q*t+k)
def unchart (q x y k : Int) : Int × Int := (-x,y-q*x-k)

theorem unchart_chart (q t u k : Int) :
    unchart q (chart q t u k).1 (chart q t u k).2 k = (t,u) := by
  simp [chart,unchart,Int.mul_neg]
  omega

theorem chart_unchart (q x y k : Int) :
    chart q (unchart q x y k).1 (unchart q x y k).2 k = (x,y) := by
  simp [chart,unchart,Int.mul_neg]
  omega

theorem first_switch (q : Int) : chart q (-1) (-q) 0 = (1,0) := by
  simp [chart]

theorem second_switch (q : Int) : chart q 0 1 0 = (0,1) := by simp [chart]

theorem doubled_residue (q t u k : Int) :
    2*(chart q t u k).2 = 2*u-2*q*t+2*k := by
  simp [chart,Int.mul_add,Int.mul_sub,Int.mul_assoc]

def move (a b e : Int) : Int := e+b-a

theorem triangle_invariant (a b c e f g : Int) :
    move a b e + move b c f + move c a g = e+f+g := by
  simp [move]; omega

def hol (e u v : Int) : Int := e-v+u

theorem split_rejoin (e u v : Int) : hol e u v+v-u=e := by
  simp [hol]; omega

theorem phase_defect_invariant (e u v a b c : Int) :
    hol (move b c e) (move a b u) (move a c v) = hol e u v := by
  simp [hol,move]; omega

def gauge (s : Int) (v : Int × Int) : Int × Int := (v.1+s*v.2,v.2)

theorem gauge_commute (s t : Int) (v : Int × Int) :
    gauge s (gauge t v) = gauge t (gauge s v) := by
  simp [gauge]; omega

-- Actual Kummer phase translation is unchanged by normalized observer gauge.
theorem color_invariant (s t a : Int) :
    (gauge (-s) (gauge t (gauge s (a,1)))).1-a=t := by
  simp [gauge]; omega

theorem gamma_pin (u z d : Int) (h : u+z=d) : u=d-z := by omega

-- A unit primitive color cannot be mistaken for a zero color modulo m>1.
theorem unit_not_zero (m : Nat) (h : 1<m) : 1 % m ≠ 0 := by
  rw [Nat.mod_eq_of_lt h]
  decide

#print axioms unchart_chart
#print axioms chart_unchart
#print axioms first_switch
#print axioms second_switch
#print axioms doubled_residue
#print axioms triangle_invariant
#print axioms split_rejoin
#print axioms phase_defect_invariant
#print axioms gauge_commute
#print axioms color_invariant
#print axioms gamma_pin
#print axioms unit_not_zero
end CUCCDegeneratio
