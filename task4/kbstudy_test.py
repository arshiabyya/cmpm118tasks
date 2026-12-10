import janus_swi as janus

janus.consult("kbstudy.pl")

print("good_student(X):", list({s["X"] for s in janus.query("good_student(X)")}))
print("bad_student(X):", list({s["X"] for s in janus.query("bad_student(X)")}))
print("good_student(bob):", janus.query_once("good_student(bob)")["truth"])
print("bad_student(steve):", janus.query_once("bad_student(steve)")["truth"])


