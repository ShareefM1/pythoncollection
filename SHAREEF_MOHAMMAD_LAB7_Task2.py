def print_subsets(arr):
    #to track index and the current subset
    def generate_subsets(index, current_subset):
        if index == len(arr):
            print(current_subset)
            return
    

        #excludes the element from subset
        generate_subsets(index + 1, current_subset)
        #includes the element from subset
        generate_subsets(index + 1, current_subset + [arr[index]])
    #recusrion starts at 0
    generate_subsets(0, [])
#driver code
def main():
    array1 = [9, 19, 2]
    array2 = [5,7,9]
    array3 = [4,6,8,0]
    print("--- Subsets for array1 ---")
    print_subsets(array1)
    print("\n--- Subsets for array2 ---")
    print_subsets(array2)
    print("\n--- Subsets for array3 ---")
    print_subsets(array3)
main()