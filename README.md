# 🐍 Python Mastery Roadmap — From Fundamentals to OOP, AI Prep & Mini Game

> **Mục tiêu:** Ôn tập và nắm vững toàn diện kiến thức Python từ gốc tới ngọn (cú pháp cốt lõi, cơ chế bộ nhớ, cấu trúc dữ liệu, hàm, kiểm thử, xử lý file/regex, OOP hiện đại, Generators/Decorators/APIs làm nền tảng cho AI, và dự án Mini Game 2D hoàn chỉnh).
>
> **Nền tảng kết hợp:** *Python Crash Course (3rd Edition)* + *Harvard CS50P* + *Modern Pythonic Idioms & AI Readiness*.

---

## 📊 Bảng Theo Dõi Tiến Độ (Progress Tracker)

> **Quy ước trạng thái:** `⬜ Chưa học` | `🔄 Đang học` | `✅ Hoàn thành`

| Chương | Tên Chương | Thư mục dự kiến | Lý thuyết | Bài tập | Trạng thái |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **01** | [Basics, Numbers & Operators](#chapter-1-basics-numbers--operators) | `chapter_01_basics/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **02** | [Strings & Formatting](#chapter-2-strings--formatting) | `chapter_02_strings/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **03** | [Conditionals & Loops](#chapter-3-conditionals--loops) | `chapter_03_control_flow/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **04** | [List & Tuple](#chapter-4-list--tuple) | `chapter_04_list_tuple/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **05** | [Dict & Set](#chapter-5-dict--set) | `chapter_05_dict_set/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **06** | [Functions & Lambda](#chapter-6-functions--lambda) | `chapter_06_functions/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **07** | [Exceptions & Unit Testing](#chapter-7-exceptions--unit-testing) | `chapter_07_exceptions_tests/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **08** | [Modules, Environment & Standard Library](#chapter-8-modules-environment--standard-library) | `chapter_08_modules_stdlib/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **09** | [File I/O, Data Formats & Regex](#chapter-9-file-io-data-formats--regex) | `chapter_09_files_regex/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **10** | [Object-Oriented Programming (OOP)](#chapter-10-object-oriented-programming-oop) | `chapter_10_oop/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **11** | [Generators, Decorators & APIs (AI Prep)](#chapter-11-generators-decorators--apis-ai-prep) | `chapter_11_advanced_apis/` | `[ ]` | `[ ]` | ⬜ Chưa học |
| **12** | [Capstone Project — Mini 2D Game (`pygame-ce`)](#chapter-12-capstone-project--mini-2d-game-pygame-ce) | `chapter_12_mini_game/` | `[ ]` | `[ ]` | ⬜ Chưa học |

---

## 📚 Nội Dung Chi Tiết 12 Chương

### Chapter 1: Basics, Numbers & Operators
- [ ] **Biến & Mô hình bộ nhớ:** Quy tắc đặt tên chuẩn PEP 8 (`snake_case`, hằng số `UPPER_CASE`), cơ chế tham chiếu Object (`id()`, `type()`), phân biệt *Mutable* vs *Immutable* (đối chiếu với biến giá trị/con trỏ trong C++).
- [ ] **Nhập / Xuất & Ép kiểu:** `print()` (`sep`, `end`), `input()`, ép kiểu tường minh (`int()`, `float()`, `str()`, `bool()`), `NoneType` (`None`).
- [ ] **Kiểu số & Toán tử:** `int` (số nguyên không giới hạn tràn bit), `float` (sai số dấu phẩy động), viết số dễ đọc với dấu gạch dưới (`1_000_000`), toán tử `+`, `-`, `*`, `/`, `//` (chia lấy nguyên), `%` (chia lấy dư), `**` (lũy thừa), toán tử gán rút gọn (`+=`, `-=`, `*=`, ...).
- [ ] **Hàm toán học cốt lõi:** Built-in (`abs()`, `round()`, `pow()`, `min()`, `max()`, `sum()`, `divmod()`) và module `math` (`sqrt`, `ceil`, `floor`, `gcd`, `pi`, `isclose`).
- [ ] **Bài tập thực hành Chương 1.**

---

### Chapter 2: Strings & Formatting
- [ ] **Khởi tạo & Đặc tính chuỗi:** Nháy đơn/kép, multi-line string (`"""..."""`), escape characters (`\n`, `\t`, `\\`, `\"`), raw string (`r"..."`), tính *Immutable* của `str`.
- [ ] **Toán tử & Truy xuất chuỗi:** Nối chuỗi (`+`), lặp chuỗi (`*`), kiểm tra tồn tại (`in`, `not in`), `len()`, Indexing âm/dương (`s[0]`, `s[-1]`) & Slicing (`s[start:stop:step]`, đảo chuỗi `s[::-1]`).
- [ ] **Các methods cốt lõi của `str`:**
  - Biến đổi chữ hoa/thường: `lower()`, `upper()`, `title()`, `capitalize()`, `swapcase()`.
  - Cắt khoảng trắng & tiền tố/hậu tố: `strip()`, `lstrip()`, `rstrip()`, `removeprefix()`, `removesuffix()`.
  - Tìm kiếm & kiểm tra: `find()`, `index()`, `count()`, `startswith()`, `endswith()`, `isdigit()`, `isalpha()`, `isalnum()`, `isspace()`.
  - Tách, ghép & thay thế: `split()`, `splitlines()`, `join()`, `replace()`.
- [ ] **Định dạng chuỗi toàn tập với `f-string`:** Nhúng biểu thức, debug nhanh `f"{x=}"`, làm tròn số thập phân (`:.2f`), phân tách hàng nghìn (`:,`), hiển thị phần trăm (`:.1%`), căn lề trái/phải/giữa (`:<10`, `:>10`, `:^10`), padding số 0 (`:05d`).
- [ ] **Bài tập thực hành Chương 2.**

---

### Chapter 3: Conditionals & Loops
- [ ] **Boolean & Toán tử logic:** Kiểu `bool`, quy tắc **Truthy / Falsy** (số `0`, chuỗi rỗng `""`, list rỗng `[]`, `None`...), toán tử so sánh chuỗi liên tiếp (`0 <= x < 10`), logic (`and`, `or`, `not` & cơ chế short-circuit), phân biệt `==` (giá trị) và `is` (định danh bộ nhớ), toán tử `in`.
- [ ] **Cấu trúc rẽ nhánh:** `if`, `elif`, `else`, biểu thức điều kiện 3 ngôi (`x if cond else y`), `match - case` (Structural Pattern Matching từ Python 3.10+ theo chuẩn CS50P).
- [ ] **Vòng lặp `while`:** Cú pháp, cờ hiệu (flag), vòng lặp nhập liệu với `break` / `continue`, toán tử Walrus (`:=`) cơ bản khi đọc input.
- [ ] **Vòng lặp `for` & `range()`:** Duyệt trực tiếp qua iterable, các dạng `range(stop)`, `range(start, stop)`, `range(start, stop, step)` (kể cả bước lùi âm), từ khóa `pass`, và cấu trúc đặc sản `for ... else` / `while ... else`.
- [ ] **Bài tập thực hành Chương 3.**

---

### Chapter 4: List & Tuple
- [ ] **List cơ bản:** Khởi tạo, tính *Mutable*, truy xuất index âm/dương, Slicing (`lst[a:b:c]`), gán thay đổi qua slice, toán tử `+`, `*`, `in`, `len()`, `min()`, `max()`, `sum()`.
- [ ] **Toàn bộ methods quan trọng của `list`:**
  - Thêm phần tử: `append()`, `extend()`, `insert()`.
  - Xóa phần tử: `pop()`, `remove()`, `clear()`, từ khóa `del`.
  - Tra cứu & Sắp xếp: `index()`, `count()`, phân biệt `lst.sort()` (in-place) vs `sorted(lst)` (tạo list mới), `reverse()` vs `reversed()`.
- [ ] **Tuple & Unpacking:** Tính *Immutable* của `tuple`, tạo tuple 1 phần tử `(x,)`, Packing & Unpacking nâng cao (`a, b = b, a`; `first, *middle, last = data`).
- [ ] **Duyệt nâng cao & Bộ nhớ:** `enumerate(lst, start=...)`, `zip(a, b)`, danh sách 2 chiều (2D Matrix), bẫy gán tham chiếu (`b = a`), **Shallow Copy** (`a.copy()`, `a[:]`) vs **Deep Copy** (`copy.deepcopy()`).
- [ ] **List Comprehension:** Biến đổi `[expr for x in iter]`, lọc điều kiện `[expr for x in iter if cond]`, rẽ nhánh và lồng nhau (2D).
- [ ] **Bài tập thực hành Chương 4.**

---

### Chapter 5: Dict & Set
- [ ] **Dictionary (`dict`):** Cơ chế Hash Table (`O(1)` tra cứu, điều kiện key phải *hashable/immutable*), khởi tạo, thêm/sửa/xóa cặp `key: value`, thứ tự chèn của `dict` hiện đại.
- [ ] **Truy xuất & Methods của `dict`:** Phân biệt `d[k]` vs `d.get(k, default)`, `setdefault()`, duyệt với `keys()`, `values()`, `items()`, cập nhật & gộp dict (`update()`, toán tử `|` và `|=`), xóa (`pop()`, `popitem()`, `clear()`).
- [ ] **Set & Frozenset:** Khởi tạo (`set()` vs `{}`), khử phần tử trùng lặp, kiểm tra tồn tại siêu tốc `O(1)`, phép toán tập hợp (`|` hợp, `&` giao, `-` hiệu, `^` hiệu đối xứng, `<=` tập con), methods (`add()`, `update()`, `remove()` vs `discard()`, `pop()`), `frozenset`.
- [ ] **Cấu trúc lồng nhau & Comprehensions:** List chứa Dict, Dict chứa List/Dict (mô phỏng JSON thực tế), **Dict Comprehension** `{k: v for ...}` & **Set Comprehension** `{x for ...}`.
- [ ] **Bài tập thực hành Chương 5.**

---

### Chapter 6: Functions & Lambda
- [ ] **Định nghĩa hàm & Phạm vi biến:** `def`, `return` (trả về đơn lẻ, trả về nhiều giá trị dạng tuple, mặc định `None`), quy tắc phạm vi biến **LEGB** (`Local`, `Enclosing`, `Global`, `Built-in`), từ khóa `global` / `nonlocal`.
- [ ] **Tham số hàm toàn diện:** Positional arguments, Keyword arguments, Default values, **bẫy kinh điển *Mutable Default Argument*** (`def add_item(x, items=[]):` và cách sửa chuẩn với `None`), `*args` và `**kwargs`, Unpacking khi gọi hàm (`func(*lst, **dct)`).
- [ ] **Code sạch & Chuẩn hiện đại:** **Type Hints** (`def calc(nums: list[int]) -> float:`), viết **Docstrings** chuẩn rõ ràng.
- [ ] **Functional Tools:** Hàm ẩn danh `lambda`, tùy biến sắp xếp `sorted(data, key=lambda x: ...)`, `min()`/`max()` với `key`, `map()`, `filter()`, `any()`, `all()`.
- [ ] **Bài tập thực hành Chương 6.**

---

### Chapter 7: Exceptions & Unit Testing
- [ ] **Hiểu về Lỗi & Traceback:** Phân biệt *SyntaxError* và *Runtime Exceptions* (`ValueError`, `TypeError`, `IndexError`, `KeyError`, `ZeroDivisionError`, `FileNotFoundError`...), cách đọc Traceback từ dưới lên để bắt bệnh nhanh.
- [ ] **Xử lý ngoại lệ chuẩn:** Cấu trúc đầy đủ `try - except - else - finally`, bắt cụ thể từng lỗi (tránh bare `except:`), gộp lỗi `except (ValueError, TypeError) as e:`, chủ động ném lỗi với `raise`, `assert`, tự tạo **Custom Exception**.
- [ ] **Unit Testing với `pytest`:** Tư duy viết hàm dễ test (tách logic khỏi `input`/`print`), viết các hàm `test_*`, kiểm tra giá trị trả về, kiểm tra ngoại lệ bằng `pytest.raises(...)`, chạy test tự động từ terminal.
- [ ] **Bài tập thực hành Chương 7.**

---

### Chapter 8: Modules, Environment & Standard Library
- [ ] **Tổ chức Module & Package:** `import module`, `import module as alias`, `from module import func`, cấu trúc thư mục nhiều file/package (`__init__.py`), ý nghĩa cốt lõi của `if __name__ == "__main__":`.
- [ ] **Môi trường ảo & Quản lý thư viện:** Tạo và kích hoạt `.venv`, cài đặt gói với `pip`, đóng băng và khôi phục phụ thuộc qua `requirements.txt`.
- [ ] **Giao tiếp dòng lệnh (CLI):** Đọc đối số với `sys.argv`, `sys.exit()`, thiết kế CLI chuyên nghiệp bằng `argparse`.
- [ ] **Thư viện chuẩn thiết yếu (Standard Library):**
  - `random` (`randint`, `choice`, `choices`, `sample`, `shuffle`, `seed`).
  - `datetime` & `time` (ngày giờ, `timedelta`, đo thời gian chạy `perf_counter`).
  - `collections` (`Counter`, `defaultdict`, `deque` — cực hữu ích cho thuật toán & AI/Data).
  - `itertools` cơ bản (`islice`, `chain`, `combinations`, `permutations`).
- [ ] **Bài tập thực hành Chương 8.**

---

### Chapter 9: File I/O, Data Formats & Regex
- [ ] **Đường dẫn & Context Manager:** Quản lý đường dẫn đa nền tảng hiện đại với `pathlib.Path` (thay thế nối chuỗi thủ công), cơ chế `with open(..., encoding="utf-8") as f:` (tương tự RAII trong C++ — tự động đóng file an toàn).
- [ ] **Đọc / Ghi các định dạng dữ liệu:**
  - Văn bản thuần (`.txt`): `read()`, `readlines()`, duyệt từng dòng tiết kiệm RAM, các mode `'r'`, `'w'`, `'a'`.
  - Dữ liệu bảng (`.csv`): `csv.reader`, `csv.writer`, `csv.DictReader`, `csv.DictWriter` (bước đệm xử lý dataset cho AI).
  - Dữ liệu cấu trúc (`.json`): `json.loads()`, `json.dumps()`, `json.load()`, `json.dump()` (`indent`, `ensure_ascii=False`).
- [ ] **Regular Expressions (`re` — Trọng tâm CS50P):** Cú pháp pattern (`.`, `*`, `+`, `?`, `{m,n}`, `^`, `$`, `[...]`, `\d`, `\w`, `\s`, `|`), capturing vs non-capturing groups `(...)` / `(?:...)`, các hàm `re.search()`, `re.match()`, `re.fullmatch()`, `re.findall()`, `re.sub()`, cờ `re.IGNORECASE`.
- [ ] **Bài tập thực hành Chương 9.**

---

### Chapter 10: Object-Oriented Programming (OOP)
- [ ] **Nền tảng Class & Object:** `class`, phương thức khởi tạo `__init__`, bản chất tham số `self`, phân biệt *Instance Attributes* và *Class Attributes*.
- [ ] **Đóng gói & Pythonic Properties:** Quy ước đặt tên `_protected` và `__private` (name mangling), thay thế getter/setter kiểu C++/Java bằng **`@property`** và `@<name>.setter` để kiểm soát dữ liệu đầu vào.
- [ ] **Các loại Method & Kế thừa:** Instance method, `@classmethod` (alternative constructors), `@staticmethod`; Kế thừa đơn/đa cấp, `super()`, ghi đè phương thức (method overriding), `isinstance()` / `issubclass()`, Đa hình & Abstract Base Classes (`abc.ABC`, `@abstractmethod`).
- [ ] **Dunder / Magic Methods & Dataclasses:** `__str__` vs `__repr__`, nạp chồng toán tử & so sánh (`__eq__`, `__lt__`, `__add__`, `__len__`, `__getitem__`, `__contains__`), viết Data Model gọn nhẹ với **`@dataclass`**.
- [ ] **Bài tập thực hành Chương 10.**

---

### Chapter 11: Generators, Decorators & APIs (AI Prep)
- [ ] **Iterators & Generators:** Giao thức `__iter__` / `__next__`, từ khóa **`yield`** tạo Generator Function, Generator Expressions `(x for x in ...)` — kỹ thuật streaming/batching dữ liệu lớn không gây tràn RAM khi huấn luyện/xử lý dữ liệu AI.
- [ ] **Closures & Decorators:** Hàm là First-Class Citizen, Closure, tự viết `@decorator` (ví dụ đo thời gian chạy hàm `@timer`, `@retry`), giữ metadata với `@functools.wraps`, tối ưu đệ quy/tính toán với `@functools.lru_cache`.
- [ ] **HTTP, REST APIs & Biến môi trường:** Giao tiếp Web/AI API thực tế bằng thư viện `requests` (`GET`, `POST`, query `params`, `headers`, gửi payload `json=...`, đặt `timeout`, kiểm tra `status_code` / `raise_for_status()`), bóc tách JSON phức tạp.
- [ ] **Bảo mật cấu hình dự án AI:** Không hardcode API Key vào code — dùng file `.env` (đã có trong `.gitignore`) kết hợp `python-dotenv` (`os.getenv()`).
- [ ] **Bài tập thực hành Chương 11.**

---

### Chapter 12: Capstone Project — Mini 2D Game (`pygame-ce`)
- [ ] **Setup & Kiến trúc OOP cho Game:** Cài đặt `pygame-ce` trong `.venv`, tách module rõ ràng (`main.py`, `settings.py`, `player.py`, `enemy.py`, `bullet.py`, `hud.py`, `game_stats.py`).
- [ ] **Game Loop & Điều khiển:** Khởi tạo cửa sổ, đồng hồ FPS (`pygame.time.Clock`), Delta Time, vòng lặp Event -> Update -> Draw, điều khiển nhân vật mượt mà và giới hạn biên màn hình.
- [ ] **Sprites, Đạn & Va chạm:** Kế thừa `pygame.sprite.Sprite` và quản lý nhóm bằng `pygame.sprite.Group`, cơ chế bắn đạn & dọn dẹp object ra khỏi màn hình, sinh đội hình kẻ địch và phát hiện va chạm (`groupcollide`, `spritecollideany`).
- [ ] **State Machine, HUD & Âm thanh:** Chuyển đổi trạng thái (Start Menu -> Playing -> Pause -> Game Over), hiển thị mạng sống/cấp độ/điểm số trực tiếp trên màn hình, tăng dần độ khó theo màn, chèn hiệu ứng âm thanh.
- [ ] **Lưu trữ & Hoàn thiện dự án:** Đọc/ghi **High Score** bền vững bằng `json` + `pathlib`, viết unit test cho logic tính điểm/trạng thái, dọn code chuẩn PEP 8 và hoàn thiện tài liệu dự án.

---

## 🛠️ Quy Trình Học Tập Cho Mỗi Chương

1. **Lý thuyết & Bản chất:** Nắm cú pháp chuẩn Python, cơ chế hoạt động dưới bộ nhớ (đối chiếu nhanh với C++ ở những chỗ dễ nhầm) và các *bẫy (pitfalls)* thường gặp.
2. **Code thực chiến:** Tự tay code bộ bài tập từ cơ bản đến tổng hợp ngay trong thư mục của chương tương ứng (`chapter_01_basics/`, `chapter_02_strings/`, ...).
3. **Code Review & Tối ưu Pythonic:** Kiểm tra kết quả, sửa lỗi, tối ưu cách viết sang chuẩn *Pythonic* ngắn gọn, sạch đẹp.
4. **Cập nhật tiến độ:** Tick `[x]` các mục đã hoàn thành trong `README.md`, đổi trạng thái chương sang `✅ Hoàn thành`, rồi `commit` & `push` lên GitHub.
