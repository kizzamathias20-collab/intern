def count(arr):
    max_val =max(arr)
    count_arr = [0]*(max_val + 1)
     
    for num in arr:
        count_arr[num] += 1
    sorted_arr = []
    for i in range(len(count_arr)):
        sorted_arr.extend([i] * count_arr[i]) 
    return sorted_arr   

if __name__ == "__main__":
    arry= [4, 2, 2, 8, 3, 3, 1]
    sorted_arr = count(arry)
    print("Sorted array:", sorted_arr)