from cats import get_cats_info 
from utils import get_path


path_to_file = get_path(__file__, "cats", "cats.txt")

res = get_cats_info(path_to_file)

print(res)