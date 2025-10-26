def insortion(list):
    length_index= range(1, len(length_index))
    for i in length_index:
        #i did not really understand the [i]
        value_sort=list[i]
        while list[i - 1] > value_sort and i > 0:
            list[i], list[i - 1] = list[i-1], list[i]
            i = i - 1
        return list
print(insortion([1,5,2,3,4,1,9,10,23]))
#im getting error and i cant wrap my head arround it i will send the assignment just to show you im working on it. but i will focus more on it tmrw