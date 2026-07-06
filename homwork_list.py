import numpy as np

arr_1 = np.arange(1,12,2)
arr_2 = np.arange(9,-7,-3)
mat = np.array([arr_1,arr_2])

list_1 = np.transpose(mat).reshape(1,12).flatten()[:11]


print(list_1)


