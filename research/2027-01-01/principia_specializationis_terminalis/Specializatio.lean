import Std

/-! Exact specialization algebra in a marked integral coefficient model.
The manuscript proves the analytic convergence and actual Kummer actions.
This file does not claim that a numerical relation lifts to an arithmetic zero. -/
namespace CUCCSpecializatio

def rail (q : Nat) (a : Int) : Nat → Int := fun p => if p=q then a else 0

theorem rail_own (q : Nat) (a : Int) : rail q a q=a := by simp [rail]
theorem distinct_rail (p q : Nat) (a b : Int) (h : p≠q) :
    rail p a q=0 ∧ rail q b q=b := by
  have hh : q≠p := Ne.symm h
  simp [rail,hh]

-- The same first-order unipotent gauge on every rail, but source address
-- determines the residual probe. No numerical identification of distinct primes.
def U (s : Int) (v : Int × Int) : Int × Int := (v.1+s*v.2,v.2)

theorem gauge_compose (s t : Int) (v : Int × Int) :
    U s (U t v)=U (s+t) v := by
  simp only [U, Int.add_mul]
  congr 1
  omega

theorem gauge_inverse (s : Int) (v : Int × Int) : U (-s) (U s v)=v := by
  rcases v with ⟨a,b⟩
  simp only [U, Int.neg_mul]
  congr 1
  omega

def wedge (v w : Int × Int) : Int := v.1*w.2-v.2*w.1

theorem wedge_stationary (s : Int) (v w : Int × Int) :
    wedge (U s v) (U s w)=wedge v w := by
  simp only [wedge,U,Int.add_mul,Int.mul_add]
  rw [Int.mul_assoc s v.2 w.2, Int.mul_left_comm v.2 s w.2]
  omega

def lower (s : Int) (v : Int × Int) : Int × Int := (s*v.2,0)

theorem square_zero (s t : Int) (v : Int × Int) :
    lower s (lower t v)=(0,0) := by simp [lower]

theorem lower_is_difference (s : Int) (v : Int × Int) :
    ((U s v).1-v.1,(U s v).2-v.2)=lower s v := by
  simp [U,lower]
  omega

-- Degree-two paired difference on two independent single-path slots.
-- This verifies the local multiplication identity; arbitrary tensor degrees
-- use the counted subset expansion proved in the manuscript.
theorem paired_top (a b s t : Int) :
    (a+s)*(b+t)-(a+s)*b-a*(b+t)+a*b=s*t := by
  simp only [Int.add_mul,Int.mul_add]
  omega

-- One actual source primitive step, with the complementary future cap.
theorem terminal_carry (u f c : Int) (h : u+f+c=0) :
    u= -f-c := by omega

-- Strong coordinate invisibility cannot be inferred across distinct marked
-- source addresses; the single-coordinate test is an explicit witness.
theorem difference_witness (p q : Nat) (a b : Int) (h : p≠q) :
    rail q b q - rail p a q=b := by
  have hh : q≠p := Ne.symm h
  simp [rail,hh]

#print axioms distinct_rail
#print axioms gauge_compose
#print axioms gauge_inverse
#print axioms wedge_stationary
#print axioms square_zero
#print axioms lower_is_difference
#print axioms paired_top
#print axioms terminal_carry
#print axioms difference_witness
end CUCCSpecializatio
