# print(l,r)
  n = r - l + 1
  S = (l + r) * n // 2
  for m in range(1, n + 1):
      min_sum = m * l + m * (m - 1) // 2
      max_sum = m * r - m * (m - 1) // 2
      if min_sum <= S <= max_sum:
          print(str(m - 1))
          break