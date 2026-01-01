
import heapq

cables_list = [60, 80, 42, 58, 11, 84, 74, 80, 2, 81]
print("Cables list is", cables_list)

heapq.heapify(cables_list)
total_cost = 0

while len(cables_list) > 1:
    min_cable1 = heapq.heappop(cables_list)
    min_cable2 = heapq.heappop(cables_list)
    meged_cable = min_cable1 + min_cable2
    total_cost += meged_cable
    heapq.heappush(cables_list, meged_cable)

print("Найоптимальніша вартість з'єднання всіх кабелів становить:", total_cost)

def merge_k_lists(lists):
    merged_list = [item for sublist in lists for item in sublist]
    result = []
    heapq.heapify(merged_list)
    while merged_list:
        result.append(heapq.heappop(merged_list))
    return result

lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Відсортований список:", merged_list)
