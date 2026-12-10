study_trait(bob, reworks_homework).
study_trait(bob, skips_class).

study_trait(jim, attends_office_hours).
study_trait(jim, crams_last_minute).

study_trait(steve, reworks_notes).
study_trait(steve, uses_pomodoro).

good_trait(uses_pomodoro).
good_trait(attends_office_hours).
good_trait(reworks_homework).
good_trait(reworks_notes).

bad_trait(skips_class).
bad_trait(crams_last_minute).

good_student(X) :- study_trait(X, Trait), good_trait(Trait).
bad_student(X) :- study_trait(X, Trait), bad_trait(Trait).

