def main():
    import sys
    input_data = sys.stdin.read().splitlines()

    def parse_case(lines, index):
        if index >= len(lines):
            return -1, index
        try:
            x = int(lines[index])
            nums_line = lines[index + 1] if index + 1 < len(lines) else ''
            nums = list(map(int, nums_line.strip().split()))
            if len(nums) != x:
                return -1, index + 2
            return sum_of_fourth_power(nums), index + 2
        except:
            return -1, index + 2

    def sum_of_fourth_power(lst):
        def helper(idx):
            if idx >= len(lst):
                return 0
            current = lst[idx]
            rest_sum = helper(idx + 1)
            if current <= 0:
                return (current ** 4) + rest_sum
            return rest_sum
        return helper(0)

    def process_tests(index, remaining, results):
        if remaining == 0:
            print('\n'.join(map(str, results)))
            return
        result, new_index = parse_case(input_data, index)
        process_tests(new_index, remaining - 1, results + [result])

    if not input_data:
        return
    try:
        total_cases = int(input_data[0])
    except:
        return

    process_tests(1, total_cases, [])

if __name__ == "__main__":
    main()
Input 
2
4
3 -1 1 10
5
9 -5 -5 -10 10
output
1
11250
