# Concept demo: DPO loss falls as the policy prefers the chosen response more than the reference does; GRPO advantage is group-normalised.
import math, statistics
dpo = lambda d, beta=0.1: -math.log(1 / (1 + math.exp(-beta * d)))   # d = (logp_c - logp_r) - (ref_c - ref_r)
assert dpo(0) == math.log(2) and dpo(5) < dpo(0) < dpo(-5)
rewards = [1.0, 0.0, 0.5, 0.5, 2.0]
mu, sd = statistics.mean(rewards), statistics.pstdev(rewards)
adv = [(x - mu) / sd for x in rewards]
assert abs(sum(adv)) < 1e-9 and max(range(5), key=adv.__getitem__) == 4
ratio, A, eps = 1.5, 1.0, 0.2
assert min(ratio * A, max(min(ratio, 1 + eps), 1 - eps) * A) == 1.2     # PPO clip bounds the update
print("OK")
