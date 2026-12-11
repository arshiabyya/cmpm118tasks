# Overview:
# Philosophical logic related to obligation and permission
# In NL: P_A ∧ P_B means both options are permitted
# When multiple agents are involved, their individual obligations & permissions indicated with subscripts
# O_i is agent a_i, and ¬O_i A means “agent a_i is not obligated to make A happen” where A could be an action by another agent

OA = True # "it is obligatory that A" or "it ought to be A"

OnotA = False #O¬A or it is obligatory that not A

PA = not OnotA # "it is permitted that A" or 𝖯A ≡ ¬O¬A

P_A = True
P_B = True
bothOptionsPermitted = P_A and P_B # P_A ∧ P_B means both options are permitted

OiA = False # agent a_i is not obligated to make A happen
notOiA = not OiA # ¬O_i A

#Standard deontic logic (SDL/KD/D)

A = True
ruleN = (not A) or OA # Necessitation Rule N: (⊨ A) -> (⊨ OA) : If A is true, then it ought to be that A

OAimpliesB = True #O(A -> B)
OB = True
axiomK = (not OAimpliesB) or ((not OA) or OB)  # Modal Axiom K: O(A -> B) -> (OA -> OB) : 
# If it ought to be that A implies B, then if it ought to be A, it ought to be B


axiomK = (not OAimpliesB) or ((not OA) or OB)  # Modal Axiom K: O(A -> B) -> (OA -> OB) : 
# If it ought to be that A implies B, then if it ought to be A, it ought to be B


axiomD = (not OA) or PA #Modal Axiom D: OA -> PA 
axiomDequivalent = (not OA) or (not OnotA) # or OA -> ¬O¬A :
# If it ought to be A, then it is permitted that A

FA = OnotA # 𝖥A means it is forbidden that A can be defined as 𝖮¬A or it is obligatory that not A

FAequivalent = not PA # ¬𝖯A or it isn't permitted that A

boxnotA = False # □¬A

diamondA = not boxnotA # ◇A ≡ ¬□¬A

oughtimpliescan = (not OA) or diamondA # If it ought to be A, then it is can be that A

capitalT = True # ⊤ means must be true
OAgivenT = capitalT
conditionalObligation = (OA == OAgivenT)  #Conditional Obligation: O(A/B) :
# Obligatory that A given B, where OA ≡ O(A/⊤) and ⊤ means must be true

wOA = True
vA = True
acceptable = (not wOA) or vA #Accessibility relations: (w ⊨ OA) -> (v ⊨ A) 
# v is acceptable if and only if all obligations in w are fulfilled in v

notA = True # A fails to hold
s = True # sanction happens
boxnotAimpliesS = (not notA) or s # A's failing to hold necessarily implies sanction
andersonOA = (OA == boxnotAimpliesS) # Anderson's Deontic Logic OA ≡ □(¬A -> s) :
# defines O in terms of necessity and a deontic constant s standing for some sanction/bad thing

boxs = False # sanction is not unavoidable ¬□s
diamondnots = True # possible to avoid sanction ◇¬s
avoidsanction = ((not boxs) == diamondnots) # ¬□s ≡ ◇¬s : possible to fulfill all obligations and avoid sanction, equivalent to SDL

B = True
OAgivenB = (not B) or A # O(A | B): obligatory that A, given B
PAgivenB = B and A # P(A | B): permissible that A, given B
# Dyadic Deontic Logic
# Problem: How to properly represent conditional obligations when it isn't clear that either representation is accurate
# Uses binary deontic operators modeled on conditional probability notation