import Std

/-! Relative endpoint cochains with cleared coefficients.
Actual relative de Rham and Galois constructions are proved in the manuscript.
This file certifies the integral algebra of the relative cone, its carried
endpoint normalization, and the two-color response under the declared action. -/
namespace CUCCCohomologia

-- One Laurent exponent j, with endpoint evaluation e = b^j-a^j.
-- d(f) is (j*f,e*f). D clears the denominator of the path primitive:
-- k*j=D*e. The cap is subtracted in the relative path pairing.
def diff (j e f : Int) : Int × Int := (j*f,e*f)
def norm (k D a c : Int) : Int := k*a-D*c

theorem exact_relative (j e k D f : Int) (cert : k*j=D*e) :
    norm k D (diff j e f).1 (diff j e f).2 = 0 := by
  simp only [norm, diff]
  rw [← Int.mul_assoc, cert, Int.mul_assoc]
  omega

theorem move_relative (j e k D a c f : Int) (cert : k*j=D*e) :
    norm k D (a+j*f) (c+e*f) = norm k D a c := by
  simp only [norm, Int.mul_add]
  rw [← Int.mul_assoc k j f, cert, Int.mul_assoc D e f]
  omega

theorem carry_reconstruction (j e k D a c f : Int)
    (ha : a=j*f) (hc : c=e*f) (cert : k*j=D*e) :
    (a,c)=diff j e f ∧ norm k D a c=0 := by
  rw [ha,hc]
  exact ⟨rfl,exact_relative j e k D f cert⟩

-- Simultaneous exact rows share a common declared denominator clearance.
structure ExactRow (D : Int) where
  j : Int
  e : Int
  k : Int
  f : Int
  certificate : k*j=D*e

def clearedBulk {D : Int} : List (ExactRow D) → Int
  | [] => 0
  | r :: rs => r.k*(r.j*r.f) + clearedBulk rs

def exactCaps {D : Int} : List (ExactRow D) → Int
  | [] => 0
  | r :: rs => r.e*r.f + exactCaps rs

theorem finite_exact_boundary {D : Int} (rs : List (ExactRow D)) :
    clearedBulk rs = D*exactCaps rs := by
  induction rs with
  | nil => simp [clearedBulk,exactCaps]
  | cons r rs ih =>
      simp only [clearedBulk,exactCaps,ih,Int.mul_add]
      rw [← Int.mul_assoc r.k r.j r.f, r.certificate, Int.mul_assoc D r.e r.f]

-- Multiple signed contributions form a genuine relative comparison: remove
-- an exact differential together with its boundary, never just the bulk.
def pairadd (a b : Int × Int) : Int × Int := (a.1+b.1,a.2+b.2)
def pairneg (a : Int × Int) : Int × Int := (-a.1,-a.2)
def pairing (a : Int × Int) := a.1-a.2

theorem sew (a b : Int × Int) : pairing (pairadd a b)=pairing a+pairing b := by
  simp [pairadd,pairing]
  omega

theorem reverse (a : Int × Int) : pairing (pairneg a) = -pairing a := by
  simp [pairneg,pairing]
  omega

-- An exact pair integrates to the same number on the path and at its cap.
theorem closed_exact (value : Int) : pairing (value,value)=0 := by
  simp [pairing]

theorem fixed_spectator (a b s : Int) (h : a=b) : s*a=s*b := by rw [h]

-- The Cech correction d(2y/x)=(x+1/x)dx/y after multiplying by x^2*y.
-- The curve equation eliminates y^2=x^3-x; this is its cleared polynomial identity.
theorem elliptic_correction (x cube : Int) :
    3*cube-x-2*(cube-x)=cube+x := by omega

def response (q x y : Int) : Int × Int := (-x,-(2*q)*x+2*y)
theorem response_det (q : Int) : (-1 : Int)*2-0*(-(2*q)) = -2 := by simp
theorem response_eliminate (q x y : Int) :
    (response q x y).2 - (2*q)*(response q x y).1=2*y := by
  simp only [response, Int.neg_mul, Int.mul_neg]
  omega
theorem response_injective (q x y u v : Int)
    (h : response q x y=response q u v) : x=u ∧ y=v := by
  have h₁ := congrArg Prod.fst h
  have h₂ := congrArg Prod.snd h
  change -x = -u at h₁
  have hh : x=u := by omega
  subst u
  change -(2*q)*x+2*y=-(2*q)*x+2*v at h₂
  exact ⟨rfl,by omega⟩

-- At 2, the second color cannot be recovered: a concrete negative control.
theorem dyadic_collision :
    (response 11 0 0).2 % 2=(response 11 0 1).2 % 2 ∧
    (0 : Int) ≠ 1 := by decide

#print axioms exact_relative
#print axioms move_relative
#print axioms carry_reconstruction
#print axioms finite_exact_boundary
#print axioms sew
#print axioms reverse
#print axioms elliptic_correction
#print axioms response_eliminate
#print axioms response_injective
#print axioms dyadic_collision
end CUCCCohomologia
