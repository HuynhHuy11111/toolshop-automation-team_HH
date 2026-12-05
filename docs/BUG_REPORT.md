# BUG REPORT – TOOLSHOP AUTOMATION TEAM HH

> - **Dự án:** Toolshop Automation Team HH
> - **Ứng dụng:** Practice Software Testing – Toolshop
> - **Phiên bản ứng dụng:** 5.0
> - **Ngày cập nhật báo cáo:** 05/12/2026
> - **Người thực hiện kiểm thử:** Huynh Huy
> - **Framework:** Python 3.12.2 · Pytest 9.2.0 · Playwright
> - **Trình duyệt:** Chromium
> - **Môi trường:** PROD và BUGGY

---

## Mục lục

1. [Mục đích](#1-mục-đích)
2. [Môi trường kiểm thử](#2-môi-trường-kiểm-thử)
3. [Kết quả chạy kiểm thử](#3-kết-quả-chạy-kiểm-thử)
4. [Danh sách phát hiện và trạng thái xác minh](#4-danh-sách-phát-hiện-và-trạng-thái-xác-minh)
5. [Chi tiết các phát hiện](#5-chi-tiết-các-phát-hiện)
6. [Các trường hợp không tính thành lỗi sản phẩm độc lập](#6-các-trường-hợp-không-tính-thành-lỗi-sản-phẩm-độc-lập)
7. [Tổng hợp mức độ ảnh hưởng và ưu tiên xử lý](#7-tổng-hợp-mức-độ-ảnh-hưởng-và-ưu-tiên-xử-lý)
8. [Kết luận](#8-kết-luận)
9. [Danh mục bằng chứng](#9-danh-mục-bằng-chứng)

---

## 1. Mục đích

Báo cáo tổng hợp kết quả kiểm thử hồi quy trên hai môi trường PROD và BUGGY, ghi nhận các hành vi không đúng với kỳ vọng, liên kết từng phát hiện với test case và ảnh bằng chứng.

Phạm vi kiểm thử tập trung vào:

- Product Search API và tìm kiếm sản phẩm trên giao diện.
- API đăng ký tài khoản và việc bảo vệ dữ liệu xác thực.
- Kiểm tra validation của biểu mẫu đăng nhập.
- Hiển thị giá từng dòng sản phẩm và tổng tiền giỏ hàng.
- Điều hướng, phân trang và các thành phần giao diện liên quan.

**Nguyên tắc phân loại:** Một test thất bại chưa tự động đồng nghĩa với một lỗi sản phẩm. Những trường hợp có khả năng xuất phát từ locator, dữ liệu kiểm thử hoặc cấu hình môi trường được đánh dấu riêng và không được tính là lỗi sản phẩm đã xác nhận cho đến khi có đủ căn cứ.

## 2. Môi trường kiểm thử

### 2.1. Thông tin môi trường

| Thành phần | PROD | BUGGY |
|---|---|---|
| Web URL | https://practicesoftwaretesting.com | https://with-bugs.practicesoftwaretesting.com |
| API URL | https://api.practicesoftwaretesting.com | https://api-with-bugs.practicesoftwaretesting.com |
| Route prefix | Rỗng | `/#` |
| Browser | Chromium | Chromium |
| Operating System | Windows 11 | Windows 11 |

### 2.2. Công cụ và thư viện

| Công cụ / thư viện | Phiên bản |
|---|---:|
| Python | 3.12.2 |
| Pytest | 9.2.0 |
| Playwright | 0.10.0 |
| pytest-bdd | 9.0.1 |
| pytest-html | 4.2.0 |
| pytest-xdist | 3.8.0 |
| pytest-rerunfailures | 16.7 |

## 3. Kết quả chạy kiểm thử

### 3.1. Môi trường PROD

**Lệnh chạy toàn bộ test:**

```powershell
pytest -n 4 `
    --tracing retain-on-failure `
    --screenshot only-on-failure `
    --html=report-prod.html `
    --self-contained-html
```

**Kết quả ghi nhận:**

| Chỉ số | Kết quả |
|---|---:|
| Tests passed | 61 |
| Tests failed | 0 |
| Thời gian | 109.53 giây |
| Worker | 4 |
| HTML report | `report-prod.html` |

**Kết luận PROD:** Toàn bộ 61 test trong lần chạy được ghi nhận đều Passed.

Các lần kiểm tra riêng sau đó cũng ghi nhận:

- Test tính giá dòng sản phẩm trong giỏ hàng: **1 passed**.
- Shopping BDD: **2 passed**.

### 3.2. Môi trường BUGGY

HTML report `report-buggy.html` hiển thị:

| Trạng thái | Số lượng hiển thị |
|---|---:|
| Failed | 26 |
| Passed | 34 |
| Error | 1 |
| Skipped | 0 |
| Expected failures | 0 |
| Unexpected passes | 0 |
| Reruns | 0 |
| Retried | 0 |

> **Lưu ý về số liệu:** Phần tiêu đề của report hiển thị 60 tests, trong khi tổng các bộ đếm Failed + Passed + Error là 61. Cần đối chiếu lại report gốc hoặc file kết quả pytest trước khi sử dụng tổng số test BUGGY làm số liệu thống kê chính thức. Báo cáo này giữ nguyên các bộ đếm hiển thị, không tự suy diễn số lượng tổng.

**Lỗi setup được ghi nhận ở test API tạo giỏ hàng:**

```text
tests/api/test_carts_api.py::
test_cart_add_product_quantity_two_is_stored

POST /carts
HTTP 404 - Resource not found
```

Trường hợp này được ghi nhận là lỗi setup/endpoint trong lần chạy. Chưa đủ căn cứ để kết luận đây là lỗi nghiệp vụ của chức năng giỏ hàng.

## 4. Danh sách phát hiện và trạng thái xác minh

Sau khi đối chiếu kết quả kiểm thử và nhận xét review của giảng viên, **6 phát hiện được xác nhận là lỗi sản phẩm**. BUG-006 được giữ lại như ghi chú về locator và không tính là lỗi chức năng.

| ID | Khu vực | Phát hiện | Mức độ | Trạng thái |
|---|---|---|---|---|
| BUG-001 | Shopping Cart | Giá dòng sản phẩm hiển thị `0.00` thay vì `24.02` | High | **Confirmed** |
| BUG-002 | User Registration API | Response có trường `password` | High | **Confirmed** |
| BUG-003 | Product Search UI | BUGGY không hiển thị `There are no products found.` khi tìm kiếm không có kết quả | Medium | **Confirmed** |
| BUG-004 | Login Validation | BUGGY hiển thị `Invalid email or password` thay vì `Email is required` khi submit form rỗng | Medium | **Confirmed** |
| BUG-005 | Navigation | Menu hiển thị sai chính tả `Contakt` thay vì `Contact` | Low | **Confirmed** |
| BUG-006 | Pagination | Khác biệt test locator giữa PROD và BUGGY; nút Next vẫn hoạt động | Low | **Not counted – locator difference** |
| BUG-007 | Product Search API | Kết quả tìm kiếm chứa sản phẩm không khớp từ khóa | High | **Confirmed** |

**Tổng số lỗi sản phẩm được xác nhận: 6.**
Danh sách gồm BUG-001, BUG-002, BUG-003, BUG-004, BUG-005 và BUG-007. BUG-006 không được tính.

## 5. Chi tiết các phát hiện

### BUG-001 – Giá dòng sản phẩm trong giỏ hàng hiển thị sai

| Thuộc tính | Nội dung |
|---|---|
| Module | Shopping Cart |
| Severity | High |
| Environment | BUGGY |
| Status | **Confirmed** |
| Test | `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]` |
| Evidence | `docs/screenshots/BUG-001.png` |

**Mô tả**

Khi thêm sản phẩm Pliers với số lượng 2, giao diện giỏ hàng hiển thị tổng tiền dòng sản phẩm là `0.00` mặc dù đơn giá và tổng tiền giỏ hàng cho thấy sản phẩm đã được tính tiền.

**Các bước tái hiện**

1. Truy cập website BUGGY.
2. Mở sản phẩm Pliers.
3. Ghi nhận đơn giá sản phẩm.
4. Thêm sản phẩm với số lượng 2.
5. Mở Shopping Cart.
6. Kiểm tra Quantity, Price và Total của dòng sản phẩm.

**Dữ liệu kiểm thử**

| Thành phần | Giá trị |
|---|---:|
| Sản phẩm | Pliers |
| Đơn giá | $12.01 |
| Số lượng | 2 |
| Tổng dòng sản phẩm mong đợi | $24.02 |
| Tổng dòng sản phẩm thực tế | $0.00 |
| Tổng tiền giỏ hàng hiển thị | $24.02 |

**Kết quả mong đợi**

Giá dòng sản phẩm phải được tính theo công thức:

```text
Line total = Unit price × Quantity
           = 12.01 × 2
           = $24.02
```

**Kết quả thực tế**

Assertion trong test thất bại:

```text
Unit price: 12.01
expected line price: 24.02
actual line prices: [0.0]
```

Ảnh chụp giao diện cũng thể hiện dòng sản phẩm có đơn giá `12.01`, số lượng `2` nhưng Total là `00.00`; tổng tiền giỏ hàng là `24.02`.

**Nhận định**

Đây là sai lệch giữa giá trị tổng của dòng sản phẩm và tổng tiền giỏ hàng. Cần kiểm tra logic tính toán hoặc binding dữ liệu của cột Total trong giỏ hàng.

**Bằng chứng:** `docs/screenshots/BUG-001.png`

---

### BUG-002 – API đăng ký tài khoản trả về trường password

| Thuộc tính | Nội dung |
|---|---|
| Module | User Registration API |
| Severity | High |
| Environment | BUGGY |
| Status | **Confirmed** |
| Test | `tests/api/test_users_api.py::test_register_response_does_not_expose_password` |
| Test liên quan | `tests/api/test_api_sprint2.py::test_api_register_does_not_expose_password` |
| Evidence | `docs/screenshots/BUG-002.png` |

**Mô tả**

Sau khi đăng ký tài khoản thành công, API BUGGY trả về trường `password` trong JSON response. Đây là dữ liệu xác thực không nên xuất hiện trong response công khai của API đăng ký.

**Các bước tái hiện**

1. Tạo email mới và mật khẩu kiểm thử.
2. Gửi request đăng ký đến endpoint:

```http
POST https://api-with-bugs.practicesoftwaretesting.com/users/register
```

3. Kiểm tra HTTP status.
4. Đọc JSON response.
5. Kiểm tra xem response có chứa key `password` hay không.
6. Đối chiếu với API PROD.

**Kết quả mong đợi**

- Đăng ký thành công trả về HTTP 201.
- Response chỉ chứa các thông tin tài khoản cần thiết.
- Không trả về trường `password` hoặc dữ liệu xác thực nhạy cảm.

**Kết quả thực tế**

Test ghi nhận:

```text
AssertionError:
the response returns the password field
```

Response BUGGY có key `password`. Giá trị quan sát được có dạng chuỗi băm, không trùng với mật khẩu người dùng gửi lên. Tuy nhiên, việc trả về trường dữ liệu xác thực vẫn là vấn đề cần xử lý.

**Đối chiếu PROD:**

```text
HTTP: 201
Password field: False
```

**Nhận định**

Không đưa giá trị password/hash thực tế vào tài liệu báo cáo. Cần loại bỏ trường `password` khỏi response và rà soát các endpoint khác có thể trả về dữ liệu xác thực.

Hai test đăng ký trong các file khác nhau cùng kiểm tra một vấn đề, do đó chỉ tính là một phát hiện, không tính thành hai bug riêng.

**Bằng chứng:** `docs/screenshots/BUG-002.png`

---

### BUG-003 – Không hiển thị thông báo khi tìm kiếm không có kết quả

| Thuộc tính | Nội dung |
|---|---|
| Module | Product Search UI |
| Severity | Medium |
| Environment | BUGGY |
| Status | **Confirmed** |
| Test | `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message[chromium]` |
| Evidence | `docs/screenshots/BUG-003.png` |

**Mô tả**

Khi người dùng tìm kiếm một từ khóa không tồn tại, giao diện BUGGY không hiển thị thông báo cho biết không tìm thấy sản phẩm. Trong khi đó, môi trường PROD hiển thị thông báo `There are no products found.` với trường hợp tìm kiếm tương tự.

**Các bước tái hiện**

1. Truy cập trang chủ BUGGY.
2. Tìm kiếm từ khóa không tồn tại:

```text
no-such-product-xyz
```

3. Chờ quá trình tìm kiếm hoàn tất.
4. Quan sát khu vực hiển thị kết quả tìm kiếm.
5. Đối chiếu với hành vi trên PROD bằng cùng từ khóa.

**Kết quả mong đợi**

- Hệ thống hoàn tất tìm kiếm.
- Khi không có sản phẩm phù hợp, giao diện hiển thị thông báo:

```text
There are no products found.
```

- Không hiển thị sản phẩm không phù hợp với từ khóa.

**Kết quả thực tế**

- Trên BUGGY, thông báo `There are no products found.` không được hiển thị sau khi tìm kiếm từ khóa không tồn tại.
- Trên PROD, thông báo này được hiển thị với cùng trường hợp tìm kiếm.
- Test tự động cũng ghi nhận phần tử `search_completed` không hiển thị:

```text
expect(home.search_completed).to_be_visible()

AssertionError: Locator expected to be visible
Actual value: hidden
```

**Nhận định**

Đây là lỗi giao diện trong trạng thái tìm kiếm không có kết quả. Người dùng không nhận được phản hồi rõ ràng khi từ khóa tìm kiếm không khớp với sản phẩm nào, khác với hành vi của PROD.

**Bằng chứng:** `docs/screenshots/BUG-003.png`

---

### BUG-004 – Form đăng nhập rỗng hiển thị sai thông báo validation

| Thuộc tính | Nội dung |
|---|---|
| Module | Authentication / Login Validation |
| Severity | Medium |
| Environment | BUGGY |
| Status | **Confirmed** |
| Test | `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors[chromium]` |
| Evidence | `docs/screenshots/BUG-004.png` |

**Mô tả**

Khi người dùng để trống email và password rồi nhấn Login, môi trường BUGGY hiển thị thông báo chung `Invalid email or password` thay vì thông báo validation `Email is required` như môi trường PROD.

**Các bước tái hiện**

1. Mở trang Login trên BUGGY.
2. Để trống email.
3. Để trống password.
4. Nhấn Login.
5. Quan sát thông báo validation hiển thị trên form.
6. Đối chiếu với PROD bằng cùng thao tác.

**Kết quả mong đợi**

Khi form được gửi với email để trống, giao diện hiển thị thông báo:

```text
Email is required
```

**Kết quả thực tế**

BUGGY hiển thị thông báo chung:

```text
Invalid email or password
```

Trong khi đó, PROD hiển thị:

```text
Email is required
```

Test tự động không tìm thấy phần tử validation email mong đợi:

```text
expect(login.email_error).to_be_visible()

AssertionError:
Locator expected to be visible
Actual value: None
Error: element(s) not found
```

**Nhận định**

Đây là sai lệch trong hành vi validation của form đăng nhập giữa BUGGY và PROD. Khi người dùng bỏ trống email, BUGGY trả về thông báo xác thực chung thay vì thông báo yêu cầu nhập email. Điều này làm giảm tính rõ ràng của phản hồi validation và không nhất quán với hành vi PROD.

**Bằng chứng:** `docs/screenshots/BUG-004.png`

---

### BUG-005 – Menu điều hướng hiển thị sai chính tả Contact

| Thuộc tính | Nội dung |
|---|---|
| Module | Navigation |
| Severity | Low |
| Environment | BUGGY |
| Status | **Confirmed** |
| Test | `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly[chromium]` |
| Evidence | `docs/screenshots/BUG-005.png` |

**Mô tả**

Trên thanh menu điều hướng của BUGGY, nhãn liên hệ hiển thị sai chính tả thành `Contakt` thay vì `Contact`. Đây là lỗi nội dung hiển thị trực tiếp trên giao diện, không phải lỗi locator.

**Các bước tái hiện**

1. Truy cập trang chủ BUGGY.
2. Quan sát thanh menu điều hướng.
3. Tìm mục liên hệ trên menu.
4. Kiểm tra nội dung chữ hiển thị của mục này.
5. Đối chiếu với nhãn tương ứng trên PROD.

**Kết quả mong đợi**

Menu điều hướng hiển thị đúng chính tả:

```text
Contact
```

**Kết quả thực tế**

Menu điều hướng trên BUGGY hiển thị:

```text
Contakt
```

Nội dung sai chính tả có thể quan sát trực tiếp trên giao diện và được thể hiện trong ảnh bằng chứng. Locator tìm kiếm tên chính xác `Contact` không tìm thấy phần tử vì nhãn thực tế đang hiển thị là `Contakt`.

**Nhận định**

Đây là lỗi nội dung giao diện (UI text/typographical error). Nhãn menu không đúng chính tả so với nội dung mong đợi và hành vi trên PROD. Không phân loại phát hiện này là lỗi locator.

**Bằng chứng:** `docs/screenshots/BUG-005.png`

---

### BUG-006 – Sai khác test locator của Pagination giữa PROD và BUGGY

| Thuộc tính | Nội dung |
|---|---|
| Module | Product Catalogue / Pagination |
| Severity | Low – Sai khác locator, không xác nhận lỗi chức năng |
| Environment | PROD và BUGGY |
| Test | `tests/ui/test_search.py::test_catalogue_larger_than_one_page_shows_next_page_button[chromium]` |
| Status | **Not counted – locator difference** |
| Evidence | `docs/screenshots/BUG-006.png` |

**Mô tả**

Test sử dụng test ID `pagination-next` để tìm nút Next. Trên PROD, locator tìm thấy phần tử. Trên BUGGY, locator này không tìm thấy phần tử do thiếu thuộc tính `data-test` tương ứng.

**Kết quả đối chiếu**

- PROD: `data-test="pagination-next"` tìm thấy 1 phần tử.
- BUGGY: `data-test="pagination-next"` không tìm thấy phần tử.
- BUGGY: locator `nav[aria-label="Pagination"] li.pagination-next a` tìm thấy nút Next.
- Nút Next hiển thị và được kích hoạt ở cả hai môi trường.
- Sau khi nhấn Next, danh sách sản phẩm chuyển sang trang thứ hai ở cả PROD và BUGGY.
- Test pagination đã chạy thành công trên cả hai môi trường.

**Kết luận**

Chức năng phân trang vẫn hoạt động bình thường. Phát hiện nằm ở sự khác biệt về thuộc tính test ID giữa hai môi trường, không phải lỗi chức năng Pagination.

Không tính BUG-006 là lỗi sản phẩm đã xác nhận. Giữ lại như một ghi chú về khả năng tương thích của automation locator.

**Bằng chứng:** `docs/screenshots/BUG-006.png`

---

### BUG-007 – Product Search API trả về sản phẩm không khớp từ khóa

| Thuộc tính | Nội dung |
|---|---|
| Module | Product Search API |
| Severity | High |
| Environment | BUGGY |
| Status | **Confirmed** |
| Test | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` |
| Test liên quan | `tests/api/test_api_sprint2.py::test_api_search_returns_matching_products[wrench]` |
| Evidence | `docs/screenshots/BUG-007.png` |

**Mô tả**

Khi tìm kiếm bằng từ khóa `wrench`, API BUGGY trả về các sản phẩm có tên không chứa từ khóa này.

**Các bước tái hiện**

1. Gửi request:

```http
GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench
```

2. Đọc danh sách sản phẩm trong trường `data`.
3. Lấy tên từng sản phẩm.
4. Kiểm tra tất cả tên có chứa chuỗi `wrench` hay không.

**Kết quả mong đợi**

Tất cả sản phẩm trả về phải có tên phù hợp với từ khóa `wrench`, theo điều kiện lọc mà test đang xác minh.

**Kết quả thực tế**

Test nhận được danh sách:

```json
[
  "Adjustable Wrench",
  "Angled Spanner",
  "Phillips Screwdriver",
  "Circular Saw"
]
```

Assertion thất bại vì các tên sau không chứa `wrench`:

- `Angled Spanner`
- `Phillips Screwdriver`
- `Circular Saw`

Test phát hiện:

```text
tests/api/test_products_api.py::
test_search_api_returns_only_matching_names[wrench]
```

Một test khác trong `test_api_sprint2.py` cũng kiểm tra hành vi tìm kiếm với từ khóa `wrench`. Hai test cùng phản ánh một vấn đề lọc kết quả, do đó chỉ tính là một phát hiện.

**Nhận định**

Đây là sai lệch trong kết quả lọc tìm kiếm của API. Cần kiểm tra điều kiện lọc keyword và bảo đảm kết quả trả về tuân thủ tiêu chí tìm kiếm.

**Bằng chứng:** `docs/screenshots/BUG-007.png`

## 6. Các trường hợp không tính thành lỗi sản phẩm độc lập

Để tránh đếm trùng và tránh quy lỗi cho ứng dụng khi nguyên nhân nằm ở test hoặc dữ liệu, các trường hợp sau được tách khỏi danh sách 6 lỗi sản phẩm đã xác nhận.

### 6.1. Hai test kiểm tra cùng một vấn đề

| Vấn đề | Các test liên quan | Cách tính |
|---|---|---|
| API đăng ký trả về trường password | `test_register_response_does_not_expose_password`; `test_api_register_does_not_expose_password` | 1 bug – BUG-002 |
| API search trả về sản phẩm không khớp | `test_search_api_returns_only_matching_names[wrench]`; `test_api_search_returns_matching_products[wrench]` | 1 bug – BUG-007 |

### 6.2. Sản phẩm Combination Pliers không có hàng trên dữ liệu API

Kết quả API kiểm tra sản phẩm Combination Pliers:

```text
name: Combination Pliers
price: 14.15
in_stock: false
```

Do sản phẩm hết hàng, input quantity trên trang chi tiết bị disabled. Playwright không thể thực hiện:

```python
self.quantity.fill("2")
```

Đây là nguyên nhân dữ liệu/precondition khiến test thao tác số lượng thất bại, không đủ căn cứ để kết luận chức năng nhập số lượng bị lỗi.

Sau khi chuyển sang sản phẩm Pliers còn hàng, test tính giá dòng sản phẩm trên PROD đã chạy Passed. Khi viết test giỏ hàng, cần chọn sản phẩm có `in_stock = true` hoặc có bước kiểm tra điều kiện tồn kho trước khi thao tác.

### 6.3. Lỗi setup API tạo giỏ hàng

Test `test_cart_add_product_quantity_two_is_stored` gặp HTTP 404 khi gọi `POST /carts` trong fixture setup.

Cần xác minh endpoint và khả năng hỗ trợ của API BUGGY trước khi xem đây là lỗi chức năng giỏ hàng. Không gộp lỗi setup này với BUG-001, vốn là sai lệch hiển thị giá dòng sản phẩm trên UI.

### 6.4. Lỗi phân tích cú pháp Gherkin tạm thời

Trong một lần chạy, file `shopping.feature` rỗng khiến pytest-bdd không thể parse feature:

```text
expected: #EOF, #Language, #TagLine, #FeatureLine,
#Comment, #Empty, got ''
```

Sau khi nội dung feature được khôi phục, hai scenario BDD đã chạy Passed. Đây là lỗi file test/tài liệu, không phải lỗi của ứng dụng.

### 6.5. Các test thất bại khác cần xem Trace trước khi lập bug riêng

HTML report BUGGY còn ghi nhận các test thất bại thuộc những khu vực như:

- Người dùng đăng nhập và mở trang Account.
- Price slider lọc sản phẩm.
- Continue Shopping.
- Contact form và file attachment.
- Thông báo sau thao tác Add to Cart.
- Category filter và các thành phần điều hướng.

Chưa đưa các trường hợp này thành bug độc lập trong báo cáo hiện tại vì nội dung Trace/Actual result tương ứng chưa được cung cấp đầy đủ để xác định nguyên nhân. Cần xem Trace, screenshot và tái hiện lại trước khi bổ sung.

**Lưu ý:** BUG-003, BUG-004 và BUG-005 không còn thuộc nhóm nghi vấn cần xác minh. Ba phát hiện này đã được xác nhận theo kết quả review của giảng viên và được tính trong tổng số 6 lỗi sản phẩm đã xác nhận.

## 7. Tổng hợp mức độ ảnh hưởng và ưu tiên xử lý

| Ưu tiên | Bug ID | Vấn đề | Hướng xử lý |
|---|---|---|---|
| P1 | BUG-002 | API response chứa trường password | Loại bỏ dữ liệu xác thực khỏi response; rà soát endpoint liên quan |
| P1 | BUG-001 | Line total hiển thị 0.00 | Kiểm tra phép tính và binding giá trị của từng dòng giỏ hàng |
| P1 | BUG-007 | Search API trả về sản phẩm không khớp | Kiểm tra logic lọc từ khóa và response |
| P2 | BUG-004 | Validation email khi form rỗng hiển thị sai thông báo | Hiển thị thông báo required phù hợp với trường email |
| P2 | BUG-003 | Empty state tìm kiếm không hiển thị | Bổ sung/khôi phục thông báo khi không có sản phẩm phù hợp |
| P3 | BUG-005 | Menu hiển thị sai chính tả `Contakt` | Sửa nhãn giao diện thành `Contact` |

Thứ tự ưu tiên trên là đề xuất triage. Severity và priority cuối cùng cần được nhóm xác nhận theo quy trình dự án. BUG-006 không nằm trong danh sách lỗi sản phẩm cần xử lý vì chức năng phân trang đã được xác minh hoạt động.

## 8. Kết luận

Lần chạy PROD được ghi nhận có **61 test Passed** trong **109.53 giây**. Đây là baseline đối chiếu cho bộ kiểm thử ở môi trường PROD.

Ở môi trường BUGGY, HTML report ghi nhận nhiều test thất bại và một lỗi setup. Bảy ảnh BUG-001 đến BUG-007 đã được lưu để phục vụ việc rà soát.

Sau khi đối chiếu các phát hiện và kết quả review của giảng viên, nhóm xác nhận **6 lỗi sản phẩm**:

1. **BUG-001:** Giá dòng sản phẩm trong giỏ hàng hiển thị sai.
2. **BUG-002:** API đăng ký tài khoản trả về trường `password`.
3. **BUG-003:** Không hiển thị thông báo `There are no products found.` khi tìm kiếm không có kết quả.
4. **BUG-004:** Form đăng nhập rỗng hiển thị `Invalid email or password` thay vì `Email is required`.
5. **BUG-005:** Menu điều hướng hiển thị sai chính tả `Contakt` thay vì `Contact`.
6. **BUG-007:** Product Search API trả về sản phẩm không khớp từ khóa.

**BUG-006 không được tính là lỗi sản phẩm:** chức năng Next vẫn hoạt động ở cả PROD và BUGGY; khác biệt chỉ nằm ở test locator.

**Đề xuất của nhóm:**

- Ưu tiên xử lý các vấn đề liên quan đến dữ liệu xác thực, tính tiền giỏ hàng và lọc tìm kiếm API.
- Ghi nhận và sửa các lỗi UI đã xác nhận ở trạng thái tìm kiếm không có kết quả, validation đăng nhập và nhãn menu.
- Không tính trùng các test cùng phát hiện một nguyên nhân.
- Sau khi có bản sửa lỗi, chạy lại regression suite trên PROD và BUGGY, lưu HTML report, screenshot và trace tương ứng.
- Cập nhật trạng thái từng bug theo kết quả retest: `Open`, `Fixed`, `Retest Passed` hoặc `Reopened`.

## 9. Danh mục bằng chứng

Các ảnh được lưu trong thư mục `docs/screenshots/` của repository:

| Evidence | Nội dung |
|---|---|
| `screenshots/BUG-001.png` | Giá dòng sản phẩm trong giỏ hàng |
| `screenshots/BUG-002.png` | Response đăng ký có trường password |
| `screenshots/BUG-003.png` | Trạng thái tìm kiếm không có kết quả |
| `screenshots/BUG-004.png` | Validation form đăng nhập rỗng |
| `screenshots/BUG-005.png` | Menu BUGGY hiển thị `Contakt` thay vì `Contact` |
| `screenshots/BUG-006.png` | Sai khác locator; Next vẫn hoạt động |
| `screenshots/BUG-007.png` | API search trả về sản phẩm không khớp từ khóa |

**File bằng chứng bổ sung:**

```text
evidence/buggy-run-1/BUG-007/api-search-comparison.json
```

Nội dung: Đối chiếu API PROD và BUGGY.

**Các report kiểm thử:**

- `report-prod.html`
- `evidence/buggy-run-1/report-buggy.html`

---

*Hết báo cáo.*
