BUG REPORT – TOOLSHOP AUTOMATION TEAM HH
Dự án: Toolshop Automation Team HH
Ứng dụng: Practice Software Testing – Toolshop
Phiên bản ứng dụng: 5.0
Ngày cập nhật báo cáo: 03/12/2026
Người thực hiện kiểm thử: Huynh Huy
Framework: Python 3.12.2, Pytest 9.2.0, Playwright
Trình duyệt: Chromium
Môi trường: PROD và BUGGY
1. Mục đích
Báo cáo tổng hợp kết quả kiểm thử hồi quy trên hai môi trường PROD và BUGGY, ghi nhận các hành vi không đúng với kỳ vọng, liên kết từng phát hiện với test case và ảnh bằng chứng.

Phạm vi kiểm thử tập trung vào:
- Product Search API và tìm kiếm sản phẩm trên giao diện.
- API đăng ký tài khoản và việc bảo vệ dữ liệu xác thực.
- Kiểm tra validation của biểu mẫu đăng nhập.
- Hiển thị giá từng dòng sản phẩm và tổng tiền giỏ hàng.
- Điều hướng, phân trang và các thành phần giao diện liên quan.
Nguyên tắc phân loại: Một test thất bại chưa tự động đồng nghĩa với một lỗi sản phẩm. Những trường hợp có khả năng xuất phát từ locator, dữ liệu kiểm thử hoặc cấu hình môi trường được đánh dấu riêng và không được tính là lỗi sản phẩm đã xác nhận cho đến khi tái hiện độc lập.
2. Môi trường kiểm thử
Thành phần	PROD	BUGGY
Web URL	https://practicesoftwaretesting.com	https://with-bugs.practicesoftwaretesting.com
API URL	https://api.practicesoftwaretesting.com	https://api-with-bugs.practicesoftwaretesting.com
Route prefix	Rỗng	/#
Browser	Chromium	Chromium
Operating System	Windows 11	Windows 11


Công cụ / thư viện	Phiên bản
Python	3.12.2
Pytest	9.2.0
Playwright	0.10.0
pytest-bdd	9.0.1
pytest-html	4.2.0
pytest-xdist	3.8.0
pytest-rerunfailures	16.7


3. Kết quả chạy kiểm thử
3.1. Môi trường PROD
Lệnh chạy toàn bộ test:
pytest -n 4 `
    --tracing retain-on-failure `
    --screenshot only-on-failure `
    --html=report-prod.html `
    --self-contained-html
Kết quả ghi nhận:
Chỉ số	Kết quả
Tests passed	61
Tests failed	0
Thời gian	109.53 giây
Worker	4
HTML report	report-prod.html


Kết luận PROD: Toàn bộ 61 test trong lần chạy được ghi nhận đều Passed.

Các lần kiểm tra riêng sau đó cũng ghi nhận:
- Test tính giá dòng sản phẩm trong giỏ hàng: 1 passed.
- Shopping BDD: 2 passed.
3.2. Môi trường BUGGY
HTML report report-buggy.html hiển thị:
Trạng thái	Số lượng hiển thị
Failed	26
Passed	34
Error	1
Skipped	0
Expected failures	0
Unexpected passes	0
Reruns	0
Retried	0
Lưu ý về số liệu: Phần tiêu đề của report hiển thị 60 tests, trong khi tổng các bộ đếm Failed + Passed + Error là 61. Cần đối chiếu lại report gốc hoặc file kết quả pytest trước khi sử dụng tổng số test BUGGY làm số liệu thống kê chính thức. Báo cáo này giữ nguyên các bộ đếm hiển thị, không tự suy diễn số lượng tổng.

Một lỗi setup được ghi nhận ở test API tạo giỏ hàng:
tests/api/test_carts_api.py::
test_cart_add_product_quantity_two_is_stored

POST /carts
HTTP 404 - Resource not found
Trường hợp này được ghi nhận là lỗi setup/endpoint trong lần chạy. Chưa đủ căn cứ để kết luận đây là lỗi nghiệp vụ của chức năng giỏ hàng.
4. Danh sách phát hiện và trạng thái xác minh
Báo cáo có 7 ảnh bằng chứng. Các phát hiện được phân loại theo mức độ chắc chắn như sau:
ID	Khu vực	Phát hiện	Mức độ	Trạng thái
BUG-001	Shopping Cart	Giá dòng sản phẩm hiển thị 0.00 thay vì 24.02	High	Có bằng chứng trực tiếp
BUG-002	User Registration API	Response có trường password	High	Có bằng chứng trực tiếp
BUG-003	Product Search UI	Trạng thái không có kết quả không hiển thị theo test	Medium	Cần xác minh hành vi UI
BUG-004	Login Validation	Không tìm thấy thông báo lỗi riêng cho email khi submit form rỗng	Medium	Cần xác minh theo đặc tả
BUG-005	Navigation	Test không tìm thấy link Contact bằng role locator	Low	Nghi vấn locator/test
BUG-006 Pagination Locator test ID khác nhau; chức năng Next vẫn hoạt động Low Sai khác locator
BUG-007	Product Search API	Kết quả tìm kiếm chứa sản phẩm không khớp từ khóa	High	Có bằng chứng trực tiếp


Cách hiểu trạng thái:
- Có bằng chứng trực tiếp: Ảnh hoặc assertion thể hiện rõ giá trị thực tế không đúng kỳ vọng.
- Cần xác minh: Test thất bại nhưng cần kiểm tra thêm giao diện, dữ liệu hoặc đặc tả để xác nhận nguyên nhân thuộc ứng dụng.
- Nghi vấn locator/test: Có dấu hiệu test không tìm thấy phần tử dù giao diện có thể vẫn hiển thị nội dung tương ứng.
5. Chi tiết các phát hiện
BUG-001 – Giá dòng sản phẩm trong giỏ hàng hiển thị sai
Thuộc tính	Nội dung
Module	Shopping Cart
Severity	High
Environment	BUGGY
Test	tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]
Evidence	docs/screenshots/BUG-001.png


Mô tả

Khi thêm sản phẩm Pliers với số lượng 2, giao diện giỏ hàng hiển thị tổng tiền dòng sản phẩm là 0.00 mặc dù đơn giá và tổng tiền giỏ hàng cho thấy sản phẩm đã được tính tiền.

Các bước tái hiện
1. Truy cập website BUGGY.
2. Mở sản phẩm Pliers.
3. Ghi nhận đơn giá sản phẩm.
4. Thêm sản phẩm với số lượng 2.
5. Mở Shopping Cart.
6. Kiểm tra Quantity, Price và Total của dòng sản phẩm.
Dữ liệu kiểm thử
Thành phần	Giá trị
Sản phẩm	Pliers
Đơn giá	$12.01
Số lượng	2
Tổng dòng sản phẩm mong đợi	$24.02
Tổng dòng sản phẩm thực tế	$0.00
Tổng tiền giỏ hàng hiển thị	$24.02


Kết quả mong đợi

Giá dòng sản phẩm phải được tính theo công thức:
Line total = Unit price × Quantity
           = 12.01 × 2
           = $24.02
Kết quả thực tế

Assertion trong test thất bại:
Unit price: 12.01
expected line price: 24.02
actual line prices: [0.0]
Ảnh chụp giao diện cũng thể hiện dòng sản phẩm có đơn giá 12.01, số lượng 2 nhưng Total là 00.00; tổng tiền giỏ hàng là 24.02.

Nhận định

Đây là sai lệch giữa giá trị tổng của dòng sản phẩm và tổng tiền giỏ hàng. Cần kiểm tra logic tính toán hoặc binding dữ liệu của cột Total trong giỏ hàng.

Bằng chứng

BUG-002 – API đăng ký tài khoản trả về trường password
Thuộc tính	Nội dung
Module	User Registration API
Severity	High
Environment	BUGGY
Test	tests/api/test_users_api.py::test_register_response_does_not_expose_password
Test liên quan	tests/api/test_api_sprint2.py::test_api_register_does_not_expose_password
Evidence	docs/screenshots/BUG-002.png


Mô tả

Sau khi đăng ký tài khoản thành công, API BUGGY trả về trường password trong JSON response. Đây là dữ liệu xác thực không nên xuất hiện trong response công khai của API đăng ký.

Các bước tái hiện
1. Tạo email mới và mật khẩu kiểm thử.
2. Gửi request đăng ký đến endpoint:
POST https://api-with-bugs.practicesoftwaretesting.com/users/register
3. Kiểm tra HTTP status.
4. Đọc JSON response.
5. Kiểm tra xem response có chứa key password hay không.
6. Đối chiếu với API PROD.
Kết quả mong đợi
- Đăng ký thành công trả về HTTP 201.
- Response chỉ chứa các thông tin tài khoản cần thiết.
- Không trả về trường password hoặc dữ liệu xác thực nhạy cảm.
Kết quả thực tế

Test ghi nhận:
AssertionError:
the response returns the password field
Response BUGGY có key password. Giá trị quan sát được có dạng chuỗi băm, không trùng với mật khẩu người dùng gửi lên. Tuy nhiên, việc trả về trường dữ liệu xác thực vẫn là vấn đề cần xử lý.

Đối chiếu PROD:
HTTP: 201
Password field: False
Nhận định

Không đưa giá trị password/hash thực tế vào tài liệu báo cáo. Cần loại bỏ trường password khỏi response và rà soát các endpoint khác có thể trả về dữ liệu xác thực.

Hai test đăng ký trong các file khác nhau cùng kiểm tra một vấn đề, do đó chỉ tính là một phát hiện, không tính thành hai bug riêng.

Bằng chứng

BUG-003 – Trạng thái tìm kiếm không có kết quả không hiển thị theo kỳ vọng
Thuộc tính	Nội dung
Module	Product Search UI
Severity đề xuất	Medium
Environment	BUGGY
Test	tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message[chromium]
Evidence	docs/screenshots/BUG-003.png


Mô tả

Khi tìm kiếm một từ khóa không tồn tại, test không quan sát được trạng thái hoàn tất tìm kiếm/no-results theo locator đã định nghĩa.

Các bước tái hiện
1. Truy cập trang chủ BUGGY.
2. Tìm kiếm từ khóa:
no-such-product-xyz
3. Chờ quá trình tìm kiếm hoàn tất.
4. Kiểm tra phần tử search_completed.
5. Kiểm tra thông báo không có sản phẩm phù hợp.
Kết quả mong đợi
- Hệ thống hoàn tất tìm kiếm.
- Giao diện hiển thị trạng thái không có kết quả.
- Không hiển thị sản phẩm không phù hợp với từ khóa.
Kết quả thực tế

Test thất bại tại:
expect(home.search_completed).to_be_visible()
Thông báo:
AssertionError: Locator expected to be visible
Actual value: hidden
Locator được ánh xạ tới phần tử:
data-test="search_completed"
Nhận định và việc cần xác minh

Bằng chứng hiện tại xác nhận phần tử mà test kiểm tra đang ở trạng thái hidden. Cần mở Trace và kiểm tra DOM sau khi tìm kiếm để xác định:
- Ứng dụng thực sự không hiển thị empty state; hay
- Locator search_completed đang trỏ tới container không phù hợp; hay
- Thao tác tìm kiếm chưa được thực hiện thành công.
Chỉ kết luận đây là lỗi sản phẩm sau khi xác nhận bằng kiểm tra giao diện độc lập.

Bằng chứng

BUG-004 – Không tìm thấy thông báo validation riêng cho email khi submit form rỗng
Thuộc tính	Nội dung
Module	Authentication / Login Validation
Severity đề xuất	Medium
Environment	BUGGY
Test	tests/ui/test_auth.py::test_login_empty_form_shows_required_errors[chromium]
Evidence	docs/screenshots/BUG-004.png


Mô tả

Khi gửi form đăng nhập với email và password để trống, test mong đợi thông báo validation riêng cho trường email nhưng không tìm thấy phần tử tương ứng.

Các bước tái hiện
1. Mở trang Login trên BUGGY.
2. Để trống email.
3. Để trống password.
4. Nhấn Login.
5. Kiểm tra phần tử có test ID email-error.
Kết quả mong đợi

Form phải ngăn việc gửi dữ liệu rỗng và hiển thị thông báo required tương ứng với trường bắt buộc theo đặc tả kiểm thử.

Kết quả thực tế

Test thất bại:
expect(login.email_error).to_be_visible()

AssertionError:
Locator expected to be visible
Actual value: None
Error: element(s) not found
Ảnh chụp cho thấy giao diện hiển thị thông báo chung:
Invalid email or password
Test không tìm thấy phần tử email-error.

Nhận định và việc cần xác minh

Cần đối chiếu đặc tả validation để xác định ứng dụng bắt buộc phải hiển thị lỗi riêng cho từng trường hay chỉ cần thông báo chung. Nếu yêu cầu là hiển thị lỗi required theo từng trường, đây là lỗi validation UI. Nếu thông báo chung được chấp nhận, cần sửa locator hoặc kỳ vọng của test.

Bằng chứng

BUG-005 – Test không tìm thấy link Contact bằng role locator
Thuộc tính	Nội dung
Module	Navigation
Severity	Chưa xếp hạng – chưa xác nhận lỗi sản phẩm
Environment	BUGGY
Test	tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly[chromium]
Evidence	docs/screenshots/BUG-005.png


Mô tả

Test kiểm tra menu điều hướng bằng locator:
get_by_role("link", name="Contact", exact=True)
Nhưng Playwright không tìm thấy phần tử tương ứng.

Các bước tái hiện
1. Mở trang chủ BUGGY.
2. Kiểm tra thanh điều hướng.
3. Tìm link có accessible role là link và accessible name chính xác là Contact.
4. Chạy assertion kiểm tra text.
Kết quả mong đợi

Locator tìm thấy link Contact và nội dung hiển thị đúng theo đặc tả.

Kết quả thực tế
AssertionError:
Locator expected to have text 'Contact'
Actual value: None
Error: element(s) not found
Ảnh chụp giao diện có hiển thị chữ Contact trên thanh điều hướng ở kích thước ảnh được cung cấp. Vì vậy, chưa đủ căn cứ để kết luận menu Contact bị thiếu.

Nhận định và việc cần xác minh

Đây có thể là vấn đề về accessible role/name, cấu trúc DOM hoặc locator trong Page Object, thay vì lỗi giao diện. Cần kiểm tra DOM/ARIA snapshot và cập nhật locator nếu ứng dụng vẫn có link Contact hợp lệ.

Phân loại: Tạm thời không tính là lỗi sản phẩm đã xác nhận.

Bằng chứng

BUG-006 – Sai khác test locator của Pagination giữa PROD và BUGGY

Thuộc tính     Nội dung
Module         Product Catalogue / Pagination
Severity       Low – Sai khác locator, không xác nhận lỗi chức năng
Environment    PROD và BUGGY
Test           tests/ui/test_search.py::test_catalogue_larger_than_one_page_shows_next_page_button[chromium]
Evidence       docs/screenshots/BUG-006.png

Mô tả

Test sử dụng test ID pagination-next để tìm nút Next. Trên PROD, locator tìm thấy phần tử. Trên BUGGY, locator này không tìm thấy phần tử do thiếu thuộc tính data-test tương ứng.

Kết quả đối chiếu

- PROD: data-test="pagination-next" tìm thấy 1 phần tử.
- BUGGY: data-test="pagination-next" không tìm thấy phần tử.
- BUGGY: locator nav[aria-label="Pagination"] li.pagination-next a tìm thấy nút Next.
- Nút Next hiển thị và được kích hoạt ở cả hai môi trường.
- Sau khi nhấn Next, danh sách sản phẩm chuyển sang trang thứ hai ở cả PROD và BUGGY.
- Test pagination đã chạy thành công trên cả hai môi trường.

Kết luận

Chức năng phân trang vẫn hoạt động bình thường. Phát hiện nằm ở sự khác biệt về thuộc tính test ID giữa hai môi trường, không phải lỗi chức năng Pagination.

Không tính BUG-006 là lỗi sản phẩm đã xác nhận. Giữ lại như một ghi chú về khả năng tương thích của automation locator.
BUG-007 – Product Search API trả về sản phẩm không khớp từ khóa
Thuộc tính	Nội dung
Module	Product Search API
Severity	High
Environment	BUGGY
Test	tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]
Test liên quan	tests/api/test_api_sprint2.py::test_api_search_returns_matching_products[wrench]
Evidence	docs/screenshots/BUG-007.png


Mô tả

Khi tìm kiếm bằng từ khóa wrench, API BUGGY trả về các sản phẩm có tên không chứa từ khóa này.

Các bước tái hiện
1. Gửi request:
GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench
2. Đọc danh sách sản phẩm trong trường data.
3. Lấy tên từng sản phẩm.
4. Kiểm tra tất cả tên có chứa chuỗi wrench hay không.
Kết quả mong đợi

Tất cả sản phẩm trả về phải có tên phù hợp với từ khóa wrench, theo điều kiện lọc mà test đang xác minh.

Kết quả thực tế

Test nhận được danh sách:
[
    'Adjustable Wrench',
    'Angled Spanner',
    'Phillips Screwdriver',
    'Circular Saw'
]
Assertion thất bại vì các tên sau không chứa wrench:
- Angled Spanner
- Phillips Screwdriver
- Circular Saw
Test phát hiện
tests/api/test_products_api.py::
test_search_api_returns_only_matching_names[wrench]
Một test khác trong test_api_sprint2.py cũng kiểm tra hành vi tìm kiếm với từ khóa wrench. Hai test cùng phản ánh một vấn đề lọc kết quả, do đó chỉ tính là một phát hiện.

Nhận định

Đây là sai lệch trong kết quả lọc tìm kiếm của API. Cần kiểm tra điều kiện lọc keyword và bảo đảm kết quả trả về tuân thủ tiêu chí tìm kiếm.

Bằng chứng

6. Các trường hợp không tính thành lỗi sản phẩm độc lập
Để tránh đếm trùng và tránh quy lỗi cho ứng dụng khi nguyên nhân nằm ở test hoặc dữ liệu, các trường hợp sau cần được tách khỏi danh sách lỗi đã xác nhận.
6.1. Hai test kiểm tra cùng một vấn đề
Vấn đề	Các test liên quan	Cách tính
API đăng ký trả về trường password	test_register_response_does_not_expose_password; test_api_register_does_not_expose_password	1 bug
API search trả về sản phẩm không khớp	test_search_api_returns_only_matching_names[wrench]; test_api_search_returns_matching_products[wrench]	1 bug


6.2. Sản phẩm Combination Pliers không có hàng trên dữ liệu API
Kết quả API kiểm tra sản phẩm Combination Pliers:
name: Combination Pliers
price: 14.15
in_stock: false
Do sản phẩm hết hàng, input quantity trên trang chi tiết bị disabled. Playwright không thể thực hiện:
self.quantity.fill("2")
Đây là nguyên nhân dữ liệu/precondition khiến test thao tác số lượng thất bại, không đủ căn cứ để kết luận chức năng nhập số lượng bị lỗi.

Sau khi chuyển sang sản phẩm Pliers còn hàng, test tính giá dòng sản phẩm trên PROD đã chạy Passed. Khi viết test giỏ hàng, cần chọn sản phẩm có in_stock = true hoặc có bước kiểm tra điều kiện tồn kho trước khi thao tác.
6.3. Lỗi setup API tạo giỏ hàng
Test test_cart_add_product_quantity_two_is_stored gặp HTTP 404 khi gọi POST /carts trong fixture setup.

Cần xác minh endpoint và khả năng hỗ trợ của API BUGGY trước khi xem đây là lỗi chức năng giỏ hàng. Không gộp lỗi setup này với BUG-001, vốn là sai lệch hiển thị giá dòng sản phẩm trên UI.
6.4. Lỗi phân tích cú pháp Gherkin tạm thời
Trong một lần chạy, file shopping.feature rỗng khiến pytest-bdd không thể parse feature:
expected: #EOF, #Language, #TagLine, #FeatureLine,
#Comment, #Empty, got ''
Sau khi nội dung feature được khôi phục, hai scenario BDD đã chạy Passed. Đây là lỗi file test/tài liệu, không phải lỗi của ứng dụng.
6.5. Các test thất bại khác cần xem Trace trước khi lập bug riêng
HTML report BUGGY còn ghi nhận các test thất bại thuộc những khu vực như:
- Người dùng đăng nhập và mở trang Account.
- Price slider lọc sản phẩm.
- Continue Shopping.
- Contact form và file attachment.
- Thông báo sau thao tác Add to Cart.
- Category filter và các thành phần điều hướng.
Chưa đưa các trường hợp này thành bug độc lập trong báo cáo hiện tại vì nội dung Trace/Actual result tương ứng chưa được cung cấp đầy đủ để xác định nguyên nhân. Cần xem Trace, screenshot và tái hiện lại trước khi bổ sung.
7. Tổng hợp mức độ ảnh hưởng và ưu tiên xử lý
Ưu tiên	Bug ID	Vấn đề	Hướng xử lý
P1	BUG-002	API response chứa trường password	Loại bỏ dữ liệu xác thực khỏi response; rà soát endpoint liên quan
P1	BUG-001	Line total hiển thị 0.00	Kiểm tra phép tính và binding giá trị của từng dòng giỏ hàng
P1	BUG-007	Search API trả về sản phẩm không khớp	Kiểm tra logic lọc từ khóa và response
P2	BUG-004	Validation email khi form rỗng	Đối chiếu đặc tả và bổ sung validation nếu cần
P2	BUG-003	Empty state tìm kiếm không hiển thị theo test	Kiểm tra trạng thái UI, DOM và locator
P3	BUG-005	Locator Contact không tìm thấy link	Kiểm tra accessible name/role và sửa Page Object nếu cần


Thứ tự ưu tiên trên là đề xuất triage. Severity và priority cuối cùng cần được nhóm xác nhận theo quy trình dự án.
8. Kết luận
Lần chạy PROD được ghi nhận có 61 test Passed trong 109.53 giây. Đây là baseline đối chiếu cho bộ kiểm thử ở môi trường PROD.

Ở môi trường BUGGY, HTML report ghi nhận nhiều test thất bại và một lỗi setup. Bảy ảnh BUG-001 đến BUG-007 đã được lưu để phục vụ việc rà soát.

Trong số các phát hiện có bằng chứng trực tiếp:
1. API đăng ký trả về trường password.
2. Giá dòng sản phẩm trong giỏ hàng hiển thị sai.
3. Product Search API trả về sản phẩm không khớp từ khóa.
Các trường hợp tìm kiếm không có kết quả và validation đăng nhập cần được đánh giá riêng theo kết quả retest. Pagination đã được xác minh hoạt động ở cả PROD và BUGGY; khác biệt chỉ nằm ở test locator. Contact vẫn được phân loại là nghi vấn locator/accessibility mismatch.

Nhóm đề xuất:
- Ưu tiên xử lý các vấn đề liên quan đến dữ liệu xác thực, tính tiền giỏ hàng và lọc tìm kiếm API.
- Xác minh các trường hợp UI còn nghi vấn trước khi mở bug chính thức.
- Không tính trùng các test cùng phát hiện một nguyên nhân.
- Sau khi có bản sửa lỗi, chạy lại regression suite trên PROD và BUGGY, lưu HTML report, screenshot và trace tương ứng.
- Cập nhật trạng thái từng bug theo kết quả retest: Open, Fixed, Retest Passed hoặc Reopened.
9. Danh mục bằng chứng
Các ảnh được lưu trong thư mục docs/screenshots/ của repository:
Evidence	Nội dung
screenshots/BUG-001.png	Giá dòng sản phẩm trong giỏ hàng
screenshots/BUG-002.png	Response đăng ký có trường password
screenshots/BUG-003.png	Trạng thái tìm kiếm không có kết quả
screenshots/BUG-004.png	Validation form đăng nhập rỗng
screenshots/BUG-005.png	Kiểm tra locator link Contact
screenshots/BUG-006.png        Sai khác locator; Next vẫn hoạt động
screenshots/BUG-007.png	API search trả về sản phẩm không khớp

evidence/buggy-run-1/BUG-007/api-search-comparison.json        Đối chiếu API PROD và BUGGY


Các report kiểm thử:
- report-prod.html
- evidence/buggy-run-1/report-buggy.html
Kết thúc báo cáo.
