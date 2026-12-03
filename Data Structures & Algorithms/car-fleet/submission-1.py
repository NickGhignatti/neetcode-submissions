class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr_len = len(position)
        car_fleet = []
        
        for idx in range(arr_len):
            car_fleet.append((position[idx], speed[idx]))
        
        car_fleet.sort(reverse = True)
        stack = [car_fleet[0]]

        for idx in range(1, arr_len):
            current_time = (target - car_fleet[idx][0]) / car_fleet[idx][1]
            previous_time = (target - stack[-1][0]) / stack[-1][1]

            if current_time > previous_time:
                stack.append(car_fleet[idx])
        
        return len(stack)
        
