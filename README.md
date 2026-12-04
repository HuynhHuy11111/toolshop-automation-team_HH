Toolshop Automation Team HH
Dự án kiểm thử tự động website Toolshop -- Sprint 1, Sprint 2 và Final
Sprint

Dự án xây dựng bộ kiểm thử tự động cho website Toolshop bằng Python,
Pytest, Playwright và pytest-bdd. Phạm vi gồm kiểm thử API, giao diện
người dùng (UI), luồng mua hàng, kiểm thử hồi quy và đối chiếu hành vi
giữa môi trường PROD và BUGGY.
- Repository:
  toolshop-automation-team_HH
- CI workflow:
  [ci.yml](.github/workflows/ci.yml)
- Bug report: [BUG_REPORT.md](docs/BUG_REPORT.md)
1. Công nghệ sử dụng
  Công nghệ              Mục đích
  Python 3.12            Ngôn ngữ lập trình
Pytest                 Tổ chức và thực thi test
Playwright             Tự động hóa trình duyệt và kiểm thử API
pytest-bdd / Gherkin   Viết kịch bản kiểm thử theo BDD
pytest-html            Xuất báo cáo kiểm thử HTML
pytest-xdist           Chạy test song song
pytest-rerunfailures   Chạy lại test thất bại theo cấu hình
Docker Compose         Khởi chạy các service Toolshop trong CI
GitHub Actions         Tự động hóa quy trình CI
Git / GitHub           Quản lý mã nguồn, branch, commit và Pull Request
2. Thành viên và phân công công việc
Nhóm gồm hai thành viên. Công việc được phân chia theo các giai đoạn
Sprint và các hạng mục triển khai trong repository.
  Thành viên              Tài khoản GitHub                                         Phần việc phụ trách
  HOANGNGUYEN1605     @HOANGNGUYEN1605   Sprint 1 và Sprint
2: xây dựng nền tảng
và cấu trúc dự án kiểm
thử; triển khai các
thành phần Page Object
Model và fixtures; phát
triển các test UI, API
và BDD; chuẩn bị dữ
liệu kiểm thử và các
trường hợp kiểm thử;
xây dựng, kiểm tra các
luồng tìm kiếm sản
phẩm, xem chi tiết sản
phẩm, giỏ hàng, đăng
nhập/tài khoản và biểu
mẫu liên hệ.
Huynh Huy           @HuynhHuy11111       Sprint 3 và hoàn
thiện đồ án: thực
hiện regression trên
môi trường BUGGY; phân
tích và xác nhận lỗi;
thu thập
screenshot/evidence;
viết và hoàn thiện
docs/BUG_REPORT.md;
cập nhật test và cấu
hình GitHub Actions cho
PROD/BUGGY; hoàn thiện
README, kiểm tra CI và
xác nhận bộ test trước
khi nộp.
Hai thành viên phối hợp trong quá trình tích hợp mã nguồn, review, xử lý
lỗi và xác nhận kết quả cuối cùng. Phân công trên thể hiện các mảng công
việc chính, không có nghĩa mỗi thành viên chỉ tham gia duy nhất một
phần.
3. Cấu trúc dự án
toolshop-automation-team_HH/
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
│   └── (test data dạng JSON)
├── docs/
│   ├── BUG_REPORT.md
│   └── screenshots/
│       ├── BUG-001.png
│       ├── BUG-002.png
│       ├── BUG-003.png
│       ├── BUG-004.png
│       ├── BUG-005.png
│       ├── BUG-006.png
│       └── BUG-007.png
├── evidence/
│   └── (evidence thu thập từ các lần chạy BUGGY)
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   ├── account_page.py
│   └── contact_page.py
├── tests/
│   ├── api/
│   ├── bdd/
│   │   ├── features/
│   │   │   └── shopping.feature
│   │   └── test_shopping_bdd.py
│   └── ui/
├── toolshop/
│   ├── docker-compose.yml
│   ├── nginx.conf
│   └── start.sh
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
Cây thư mục trên thể hiện các thành phần chính của dự án; các thư mục
tests/api, tests/ui, data và evidence còn chứa những tệp kiểm
thử hoặc dữ liệu liên quan khác.
4. Phạm vi kiểm thử và test cases
Bộ test bao gồm API, UI và BDD. Các test case tiêu biểu được tổng hợp
dưới đây; dữ liệu đầu vào cần phù hợp với dữ liệu thực tế trên môi
trường được kiểm thử.
4.1. API testing
  ID             Chức năng      Mô tả / thao tác     Input                        Kết quả mong
đợi
  API-01         API status     Gửi GET tới endpoint Không có                     HTTP 200 và
/status                                         phản hồi hợp
lệ

  API-02         Danh sách sản  Gửi GET /products  Không có                     HTTP 200; JSON
phẩm                                                             có cấu trúc
hợp lệ, sản
phẩm có ID,
tên và giá hợp
lệ

  API-03         Tìm kiếm sản   Gửi GET              q=pliers                   Kết quả phù
phẩm           /products/search                                hợp với từ
khóa

  API-04         Tìm kiếm sản   Gửi GET              q=hammer                   Các kết quả
phẩm           /products/search                                phù hợp với từ
khóa

  API-05         Đăng ký        Gửi yêu cầu đăng ký  Email mới và mật khẩu kiểm   Đăng ký thành
hợp lệ và kiểm tra   thử                          công; response
JSON trả về                                       không trả
trường mật
khẩu

  API-06         Xử lý lỗi HTTP Gửi request tới      /users/me,                 Trả đúng HTTP
endpoint cần xác     /products/does-not-exist   401 và HTTP
thực hoặc sản phẩm                                404
không tồn tại                                     
API-07         Bearer Token   Gửi GET /users/me  Bearer token của tài khoản   HTTP 200;
kèm token hợp lệ     test                         email trả về
khớp tài khoản
đã đăng ký
Các test tìm kiếm được tham số hóa và đọc bộ dữ liệu từ file JSON để
kiểm tra nhiều từ khóa.
4.2. UI testing
  ID             Chức năng      Mô tả / thao   Input                   Kết quả mong
tác                                    đợi
  UI-01          Tìm kiếm       Mở trang chủ,  pliers hoặc hammer  Hiển thị sản
nhập từ khóa                           phẩm phù hợp
và chờ kết quả                         với từ khóa

  UI-02          Tìm kiếm       Tìm từ khóa    no-such-product-xyz   Hiển thị trạng
không có kết                           thái không có
quả                                    kết quả

  UI-03          Giỏ hàng       Mở sản phẩm,   Pliers, quantity 2      Giỏ hàng có
đặt số lượng                           đúng sản phẩm
và nhấn Add to                         và số lượng
Cart                                   

  UI-04          Giỏ hàng       Kiểm tra thành Đơn giá × số lượng      Thành tiền
tiền của dòng                          dòng bằng đơn
sản phẩm                               giá nhân số
lượng, sai số
tối đa 0.01

  UI-05          Giỏ hàng       Tiếp tục mua   Hammer                  Quay lại danh
sắm từ trang                           sách sản phẩm
giỏ hàng                               

  UI-06          Đăng nhập      Gửi form đăng  Email/password không    Hiển thị thông
nhập rỗng hoặc hợp lệ                  báo validation
thông tin                              phù hợp
không hợp lệ                           

  UI-07          Bộ lọc giá     Điều chỉnh     Maximum price           Không hiển thị
price slider                           sản phẩm vượt
đến giá tối đa                         quá giới hạn

  UI-08          Phân trang     Chuyển sang    Trang 1 → trang 2       Nút Next hoạt
trang sản phẩm                         động và danh
tiếp theo                              sách sản phẩm
thay đổi

  UI-09          Danh mục       Chọn bộ lọc    Category hợp lệ         Chỉ hiển thị
category                               sản phẩm thuộc
danh mục

  UI-10          Contact        Kiểm tra       Tệp .txt              Các trường cần
trường nhập                            thiết hiển
liệu và đính                           thị; tệp hợp
kèm tệp TXT                            lệ được chọn
UI-11          Tài khoản      Đăng nhập và   Tài khoản kiểm thử hợp  Người dùng
mở My Account  lệ                      truy cập được
trang tài
khoản
4.3. BDD -- luồng mua hàng
Các scenario trong tests/bdd/features/shopping.feature mô tả luồng tìm
kiếm sản phẩm, thêm vào giỏ hàng và kiểm tra giá.
  Scenario      Từ khóa       Sản phẩm               Số lượng Kết quả mong
đợi
  Find a        pliers      Pliers                        2 Giỏ hàng có
product by                                                  Pliers; line
search and                                                  price bằng
add it to the                                               đơn giá × 2;
cart                                                        tổng giỏ bằng
tổng các line
price
Find a        hammer      Claw Hammer                   3 Giỏ hàng có
product by                                                  Claw Hammer;
search and                                                  line price
add it to the                                               bằng đơn giá
cart                                                        × 3; tổng giỏ
bằng tổng các
line price
Lưu ý dữ liệu: Combination Pliers được API trả về với
in_stock = false trong lần kiểm tra đã thực hiện. Vì vậy, test giỏ
hàng sử dụng sản phẩm Pliers có in_stock = true, tránh kiểm tra thao
tác mua hàng trên sản phẩm hết hàng.
5. Cài đặt và cách chạy test
5.1. Yêu cầu môi trường
- Python 3.12.
- Git.
- Kết nối Internet.
- Trình duyệt được Playwright hỗ trợ.
- Docker chỉ cần khi khởi chạy môi trường Toolshop local/container
  theo cấu hình của dự án hoặc khi thực hiện CI tương ứng.
5.2. Cài đặt trên Windows (PowerShell)
git clone https://github.com/HuynhHuy11111/toolshop-automation-team_HH.git
cd toolshop-automation-team_HH

py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
Nếu PowerShell chặn kích hoạt virtual environment, chạy lệnh sau trong
phiên PowerShell hiện tại:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
5.3. Cài đặt trên macOS
git clone https://github.com/HuynhHuy11111/toolshop-automation-team_HH.git
cd toolshop-automation-team_HH

python3.12 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install
5.4. Chạy test cơ bản
Chạy toàn bộ test:
pytest
Chạy song song với bốn worker:
pytest -n 4
Chạy nhóm smoke test:
pytest -m smoke
Chạy riêng UI, API hoặc BDD:
pytest tests/ui -v
pytest tests/api -v
pytest tests/bdd -v
Chạy một test cụ thể:
pytest tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity -v -s
5.5. Chạy trên môi trường PROD
Windows PowerShell:
$env:BASE_URL = "https://practicesoftwaretesting.com"
$env:API_URL = "https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = ""

pytest --browser chromium -v
macOS:
export BASE_URL="https://practicesoftwaretesting.com"
export API_URL="https://api.practicesoftwaretesting.com"
export ROUTE_PREFIX=""

pytest --browser chromium -v
5.6. Chạy trên môi trường BUGGY
BUGGY là môi trường chứa các lỗi được cố ý đưa vào để phục vụ kiểm thử
và thực hành phát hiện lỗi.

Windows PowerShell:
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"

pytest --browser chromium -v `
  --tracing retain-on-failure `
  --screenshot only-on-failure `
  --html=report-buggy.html `
  --self-contained-html
macOS:
export BASE_URL="https://with-bugs.practicesoftwaretesting.com"
export API_URL="https://api-with-bugs.practicesoftwaretesting.com"
export ROUTE_PREFIX="/#"

pytest --browser chromium -v \
  --tracing retain-on-failure \
  --screenshot only-on-failure \
  --html=report-buggy.html \
  --self-contained-html
Khi chuyển môi trường, cần cập nhật cả BASE_URL, API_URL và
ROUTE_PREFIX. Một số test có thể thất bại là kết quả dự kiến khi ứng
dụng BUGGY bộc lộ lỗi; cần đọc report và đối chiếu với bug report, không
tự động xem mọi test fail là lỗi của test script.
5.7. Xem Playwright Trace
Sau khi chạy test với --tracing retain-on-failure, tìm trace.zip
trong thư mục test-results.

Windows PowerShell:
$trace = Get-ChildItem .\test-results -Recurse -Filter trace.zip |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1

playwright show-trace $trace.FullName
macOS:
find test-results -name trace.zip -print
playwright show-trace path/to/trace.zip
Trace Viewer giúp xem lại thao tác trình duyệt, DOM snapshot, ảnh chụp
và thông tin network tại thời điểm test chạy.
6. Continuous Integration -- GitHub Actions
Workflow: [ci.yml](.github/workflows/ci.yml)
6.1. Điều kiện kích hoạt
Workflow được cấu hình chạy khi:
- Push lên nhánh main.
- Tạo hoặc cập nhật Pull Request hướng tới main.
- Người dùng chạy thủ công qua workflow_dispatch.
6.2. PROD job
PROD job sử dụng browser matrix:

  Browser    Job
  Chromium   test (chromium)
Firefox    test (firefox)
WebKit     test (webkit)

Các bước chính:
1. Checkout source code.
2. Khởi chạy Toolshop containers bằng Docker Compose.
3. Cài Python 3.12 và dependencies.
4. Cài browser tương ứng.
5. Khởi động/chờ Toolshop và nạp seed data qua toolshop/start.sh.
6. Chạy test với hai worker, retry một lần và thu thập trace/screenshot
   khi thất bại.
7. Tạo HTML report và upload artifact.
6.3. BUGGY job
BUGGY job chạy bộ regression trên Chromium. Job được cấu hình
continue-on-error: true để các lỗi đã biết trên môi trường BUGGY không
chặn toàn bộ workflow PROD.

Job tạo report-buggy.html và upload report cùng dữ liệu trong
test-results/ để phục vụ điều tra. Vì BUGGY chứa lỗi có chủ đích, job
này có thể có test thất bại; cần xem report và artifact để xác nhận lỗi.
6.4. Artifact
Các artifact được đặt tên theo browser và môi trường, ví dụ:
- report-chromium
- report-firefox
- report-webkit
- report-buggy
Tên artifact thực tế được xác định trong workflow. Có thể tải artifact
từ trang GitHub
Actions
của repository.
7. Kết quả chạy và bằng chứng
7.1. Kết quả PROD
Trong lần chạy local gần nhất được ghi nhận trong quá trình hoàn thiện
đồ án:
  Lệnh                                        Kết quả
  pytest -n 4                               61 passed trong 75.39 giây

  pytest -m smoke -v                        10 passed, 51 deselected trong
30.33 giây

  pytest tests/api/test_api_sprint2.py -v   10 passed trong 9.24 giây
pytest tests/ui/test_sprint3.py -v        3 passed trong 9.18 giây
Đây là kết quả chạy local được ghi nhận; kết quả CI trên GitHub Actions
cần được kiểm tra riêng theo từng browser.
7.2. Kết quả BUGGY
Báo cáo BUGGY ban đầu ghi nhận:
- 26 Failed
- 34 Passed
- 1 Error
Các lỗi được dùng để phân tích hành vi sai của môi trường BUGGY và được
tổng hợp trong [BUG_REPORT.md](docs/BUG_REPORT.md). Số liệu trên
là kết quả của lần chạy ban đầu, không đại diện cho mọi lần chạy lại sau
đó.
7.3. Ảnh bằng chứng lỗi
Các ảnh screenshot được lưu trong docs/screenshots/:
- [BUG-001.png](docs/screenshots/BUG-001.png)
- [BUG-002.png](docs/screenshots/BUG-002.png)
- [BUG-003.png](docs/screenshots/BUG-003.png)
- [BUG-004.png](docs/screenshots/BUG-004.png)
- [BUG-005.png](docs/screenshots/BUG-005.png)
- [BUG-006.png](docs/screenshots/BUG-006.png)
- [BUG-007.png](docs/screenshots/BUG-007.png)
8. Bug report
Nhóm đã ghi nhận và phân tích lỗi trên môi trường BUGGY. Báo cáo chi
tiết gồm mô tả lỗi, bước tái hiện, kết quả thực tế, kết quả mong đợi và
bằng chứng screenshot.

[Mở báo cáo lỗi -- docs/BUG_REPORT.md](docs/BUG_REPORT.md)

Các ảnh bằng chứng tương ứng nằm trong thư mục
[](docs/screenshots/).
9. Sử dụng AI trong quá trình thực hiện đồ án
9.1. Công cụ AI
Nhóm sử dụng ChatGPT (OpenAI) như một công cụ hỗ trợ quá trình học tập,
phân tích, phát triển test và hoàn thiện tài liệu. AI đóng vai trò trợ
lý kỹ thuật; không thay thế việc thực hiện, kiểm tra và chịu trách nhiệm
của thành viên nhóm.
9.2. Các công việc AI đã hỗ trợ
  Công việc               Nội dung AI hỗ trợ      Phần việc do thành viên
thực hiện
  Phân tích yêu cầu       Giải thích yêu cầu đồ   Đối chiếu đề bài, lựa
án, chia nhỏ nhiệm vụ   chọn phạm vi và phân
theo Sprint và gợi ý    công
thứ tự thực hiện        

  Học công nghệ           Giải thích Python,      Tạo môi trường,
Pytest, Playwright,     viết/chỉnh sửa code và
BDD, Git và GitHub      thực hành
Actions                 

  Debug test              Đọc log                 Chạy lại test, kiểm tra
pytest/Playwright, phân DOM/screenshot/trace,
tích nguyên nhân        sửa code và xác nhận
timeout, locator và     kết quả
assertion thất bại; đề
xuất hướng sửa          

  Kiểm thử API            Hướng dẫn đọc response, Gọi API thực tế, kiểm
status code và dữ liệu  tra in_stock, đối
sản phẩm                chiếu dữ liệu và kết
quả

  BUGGY regression        Hướng dẫn phân loại     Chạy regression, chọn
lỗi, lưu                bằng chứng, xác nhận
screenshot/trace và xây lỗi và cập nhật
dựng nội dung bug       docs/BUG_REPORT.md
report                  

  CI/CD                   Giải thích workflow,    Chỉnh sửa workflow,
browser matrix,         chạy CI và kiểm tra kết
artifact, retry và chạy quả
song song               
Tài liệu                Hỗ trợ soạn thảo, cấu   Kiểm tra tính chính
trúc và rà soát README  xác, bổ sung thông tin
nhóm và hoàn thiện tài
liệu
9.3. Mức độ hỗ trợ AI
Nhóm ước tính AI hỗ trợ khoảng 40% đối với hoạt động tư vấn kỹ thuật,
phân tích lỗi và soạn thảo tài liệu trong quá trình thực hiện đồ án.

Đây là ước lượng mô tả mức độ AI đồng hành trong quy trình làm việc,
không phải tỷ lệ dòng code do AI tạo ra, không phải kết quả đo tự động
và không có nghĩa AI thực hiện 40% toàn bộ dự án.

Thành viên nhóm trực tiếp thực hiện các công việc quan trọng: thao tác
trên repository, chạy lệnh, chỉnh sửa và tích hợp code, kiểm tra ứng
dụng, thu thập bằng chứng, đánh giá đề xuất của AI và quyết định phiên
bản cuối cùng.
9.4. Commit thể hiện quá trình sử dụng AI
Lịch sử Git đã ghi nhận hai commit liên quan trực tiếp đến phần
assertion giỏ hàng:
  Commit                              Nội dung
  08bc457                           Add original AI-generated cart
total draft -- lưu bản nháp ban đầu
có AI hỗ trợ
b64aaf5                           Review and improve AI-generated
cart assertions -- rà soát và cải
thiện assertion được AI hỗ trợ
Quy trình sử dụng AI gồm tạo bản nháp, thành viên xem xét, chỉnh sửa và
kiểm thử lại trước khi chấp nhận thay đổi. Các commit trên là bằng chứng
cho phần công việc assertion giỏ hàng; các hoạt động tư vấn, debug và
viết tài liệu được mô tả tại bảng 9.2.
10. Vì sao chọn cấu hình chạy song song?
Dự án sử dụng pytest-xdist để rút ngắn thời gian chạy bộ test. Cấu
hình local và CI có thể khác nhau do tài nguyên máy chạy khác nhau.
  Cấu hình                         Giá trị sử dụng         Lý do
  Local workers                    -n 4                  Máy local có thể chạy
bốn worker; lần chạy
được ghi nhận hoàn
thành 61 test trong
75.39 giây

  CI workers                       -n 2                  Giữ mức song song vừa
phải trên GitHub-hosted
runner, hạn chế tranh
chấp CPU/RAM và tải
đồng thời lên ứng dụng

  Browser matrix                   Chromium, Firefox,      Kiểm tra tính tương
WebKit                  thích trên các engine
trình duyệt khác nhau

  fail-fast: false               Không dừng matrix ngay  Vẫn thu được kết quả từ
khi một browser thất    các browser còn lại
bại                     

  --reruns 1                     Chạy lại test thất bại  Giảm ảnh hưởng của lỗi
một lần trong job PROD  không ổn định tạm thời;
vẫn phải xem xét các
test tiếp tục thất bại

  --tracing retain-on-failure    Giữ trace khi test thất Có dữ liệu để điều tra
bại                     nguyên nhân

  --screenshot only-on-failure   Chụp ảnh khi test thất  Lưu bằng chứng trực
bại                     quan mà không tạo quá
nhiều ảnh không cần
thiết
--html và                      Tạo HTML report độc lập Dễ xem và chia sẻ kết
--self-contained-html                                  quả test
Chạy song song có thể làm tăng tải lên website và làm lộ các vấn đề phụ
thuộc dữ liệu dùng chung. Vì vậy, test cần độc lập, dữ liệu kiểm thử cần
được chuẩn bị phù hợp và kết quả cần được xác nhận lại khi có dấu hiệu
flaky.
11. Quy trình làm việc nhóm
1. Tạo feature branch từ nhánh làm việc phù hợp.
2. Nhận và thực hiện nhiệm vụ được phân công.
3. Chạy test liên quan trên môi trường PROD.
4. Chạy regression trên BUGGY khi cần thu thập lỗi.
5. Kiểm tra report, screenshot và trace.
6. Cập nhật tài liệu và bug report.
7. Commit, push lên remote và tạo Pull Request.
8. Thành viên được phân công review và approve Pull Request.
9. Chỉ merge khi các điều kiện review và CI theo quy định của nhóm đã
   được đáp ứng.
Project: Toolshop Automation Team HH
Repository:
HuynhHuy11111/toolshop-automation-team_HH
Testing Framework: Python + Pytest + Playwright + pytest-bdd
CI Platform: GitHub Actions
