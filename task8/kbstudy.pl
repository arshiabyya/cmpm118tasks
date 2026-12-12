study_trait(bob, reworks_homework).
study_trait(bob, skips_class).

study_trait(jim, attends_office_hours).
study_trait(jim, crams_last_minute).

study_trait(steve, reworks_notes).
study_trait(steve, uses_pomodoro).

study_trait(brad, skips_class).
study_trait(brad, crams_last_minute).
study_trait(brad, attends_office_hours).

study_trait(joe, skips_class).

study_trait(chuck, uses_pomodoro).
study_trait(chuck, reworks_notes).
study_trait(chuck, reworks_homework).
study_trait(chuck, crams_last_minute).

good_trait(uses_pomodoro).
good_trait(attends_office_hours).
good_trait(reworks_homework).
good_trait(reworks_notes).

bad_trait(skips_class).
bad_trait(crams_last_minute).

good_student(X) :- study_trait(X, Trait), good_trait(Trait).
bad_student(X) :- study_trait(X, Trait), bad_trait(Trait).

consistent_student(X) :- good_student(X), not(bad_student(X)).

unpredictable_student(X) :- good_student(X), bad_student(X).

inconsistent_student(X) :- bad_student(X), not(good_student(X)).

not_at_risk_student(X) :- consistent_student(X).

at_risk_student(X) :- inconsistent_student(X); unpredictable_student(X).

passing_student(X) :- good_student(X), not_at_risk_student(X).

needs_counseling(X) :- at_risk_student(X), not(good_student(X)).