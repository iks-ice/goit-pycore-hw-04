from salary import total_salary 
from utils import get_path


path_to_file = get_path(__file__, "salary", "salaries.txt")

res = total_salary(path_to_file)

print(res)