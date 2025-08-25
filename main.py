import numpy as np

def simulate_one_trial(p,rng=np.random.default_rng()) -> int:
  """

  Args:
    p: probability of coming up a head
    rng: random number generator

  Returns: the number of flips needed to obtain the first head.

  """
  flips = 0
  while True:
    flips += 1
    toss = rng.random()
    # print("{:.2f}".format(toss))
    if toss < p:
      return flips

def simulate_coin_trials(p=1/3, ntrials=5000, page=100) -> float:
  sumflips = 0
  for i in np.arange(ntrials):
    flips=simulate_one_trial(p)
    sumflips += flips
    if (i+1) % page == 0:
      print("After", (i+1), "trials", "average is", sumflips/(i+1), "per trial")
  avg = sumflips/ntrials
  print("Overall", avg, "per trial")
  return avg

simulate_coin_trials(p=1/3, ntrials=100000, page=1000)