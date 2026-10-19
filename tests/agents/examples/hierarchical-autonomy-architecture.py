# Concept demo: layered Sense-Plan-Act; a lower reactive layer can veto the planner's command.
def mission(): return "goto_goal"
def planner(cmd): return {"v": 2.0}
def reactive(cmd, obstacle_dist): return {"v": 0.0} if obstacle_dist < 1.0 else cmd
assert reactive(planner(mission()), 5.0)["v"] == 2.0
assert reactive(planner(mission()), 0.5)["v"] == 0.0
print("OK")
