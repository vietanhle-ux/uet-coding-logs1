def sap_xep_chan_le(arr):
  chan = []
  le = []

  for x in arr:
    if x % 2 == 0:
      chan.append(x)
    else:
      le.append(x)

  for i in range(len(chan)):
    for j in range(i + 1, len(chan)):
      if chan[i] > chan[j]:
        chan[i], chan[j] = chan[j], chan[i]

  for i in range(len(le)):
    for j in range(i + 1, len(le)):
      if le[i] < le[j]:
        le[i], le[j] = le[j], le[i]

  return chan + le

arr = list(map(int,input().strip().strip('[]').split(',')))
print(sap_xep_chan_le(arr))
