# BUG REPORT – TOOLSHOP AUTOMATION TEAM HH

**Project:** Toolshop Automation Team HH  
**Application:** Practice Software Testing – Toolshop  
**Version:** 5.0  
**Report date:** 01/12/2026  
**Tester:** Huynh Huy  
**Testing framework:** Python 3.12 + Pytest + Playwright  
**Browser:** Chromium  
**Testing environments:** PROD and BUGGY

---

## 1. Mục đích kiểm thử

Báo cáo này ghi nhận các lỗi được phát hiện khi thực hiện kiểm thử hồi quy trên phiên bản BUGGY của ứng dụng Toolshop.

Mục tiêu:
- Phát hiện lỗi trong chức năng tìm kiếm sản phẩm.
- Kiểm tra bảo mật API đăng ký tài khoản.
- Kiểm tra chức năng xác thực người dùng.
- Kiểm tra tính chính xác của giỏ hàng.
- Kiểm tra phản hồi của hệ thống khi thêm sản phẩm vào giỏ hàng.

## 2. Môi trường kiểm thử

| Thành phần | Thông tin |
|---|---|
| PROD URL | https://practicesoftwaretesting.com |
| PROD API | https://api.practicesoftwaretesting.com |
| BUGGY URL | https://with-bugs.practicesoftwaretesting.com |
| BUGGY API | https://api-with-bugs.practicesoftwaretesting.com |
| ROUTE_PREFIX (PROD) | Empty |
| ROUTE_PREFIX (BUGGY) | /# |
| Python | 3.12.2 |
| Pytest | 9.2.0 |
| Playwright | Python Playwright |
| Browser | Chromium |
| Operating System | Windows 11 |

## 3. Danh sách lỗi phát hiện

| Bug ID | Chức năng | Mô tả lỗi | Mức độ |
|---|---|---|---|
| BUG-01 | Product Search API | Tìm kiếm trả về sản phẩm không liên quan | High |
| BUG-02 | User Registration API | API trả về trường dữ liệu password | Critical |
| BUG-03 | Authentication | Người dùng đã đăng nhập không truy cập được trang tài khoản | High |
| BUG-04 | Shopping Cart | Tổng tiền dòng sản phẩm hiển thị sai | High |
| BUG-05 | Add to Cart | Hiển thị thông báo lỗi dù sản phẩm đã được thêm thành công | Medium |

---

## 4. Chi tiết các lỗi

### BUG-01: Product Search API trả về sản phẩm không liên quan

**Bug ID:** BUG-01  
**Module:** Product Search API  
**Severity:** High  
**Environment:** BUGGY

**1. Mô tả lỗi**

Khi gửi yêu cầu tìm kiếm sản phẩm với từ khóa `wrench`, API của phiên bản BUGGY trả về nhiều sản phẩm không liên quan đến từ khóa tìm kiếm.

**2. Các bước tái hiện**

1. Mở PowerShell.
2. Gửi yêu cầu đến API BUGGY:

```powershell
Invoke-RestMethod `
"https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench"
```

3. Kiểm tra danh sách sản phẩm trong trường `data`.
4. Thực hiện yêu cầu tương tự trên API PROD để đối chiếu.

**3. Kết quả mong đợi**

API chỉ trả về những sản phẩm phù hợp với từ khóa tìm kiếm.

**4. Kết quả thực tế**

BUGGY trả về:

- Adjustable Wrench
- Angled Spanner
- Phillips Screwdriver
- Circular Saw

Trong khi PROD chỉ trả về:

- Adjustable Wrench

Các sản phẩm Phillips Screwdriver và Circular Saw không liên quan đến từ khóa `wrench`.

**5. Test phát hiện lỗi**

`tests/api/test_api_sprint2.py`

Test liên quan:

`test_api_search_returns_matching_products[wrench]`

**6. Bằng chứng**

![BUG-01 – API search trả về sản phẩm không liên quan](images/bug-01-search-api.png)

---

### BUG-02: API đăng ký tài khoản làm lộ trường password

**Bug ID:** BUG-02  
**Module:** User Registration API  
**Severity:** Critical  
**Environment:** BUGGY

**1. Mô tả lỗi**

API đăng ký tài khoản trên phiên bản BUGGY trả về trường `password` trong response sau khi đăng ký thành công.

Đây là vấn đề bảo mật vì thông tin xác thực không nên được đưa vào response đăng ký tài khoản.

**2. Các bước tái hiện**

1. Tạo email và mật khẩu mới.
2. Gửi yêu cầu POST đến:

```text
https://api-with-bugs.practicesoftwaretesting.com/users/register
```

3. Đăng ký một tài khoản mới.
4. Kiểm tra các trường trong JSON response.
5. Đối chiếu với API PROD.

**3. Kết quả mong đợi**

- API trả về HTTP 201 khi đăng ký thành công.
- Response chứa thông tin tài khoản cần thiết.
- Không trả về trường `password` hoặc dữ liệu xác thực nhạy cảm.

**4. Kết quả thực tế**

Kết quả kiểm tra BUGGY:

```text
HTTP status: 201
Response keys:
['address', 'city', 'country', 'dob', 'email',
 'first_name', 'id', 'last_name', 'password',
 'phone', 'postcode', 'role', 'state']

Password field exists: True
Password equals submitted password: False
```

Kết quả PROD:

```text
HTTP: 201
Password field: False
```

Như vậy, BUGGY trả về trường `password`, mặc dù giá trị trả về không trùng với mật khẩu ban đầu.

**5. Test phát hiện lỗi**

`tests/api/test_api_sprint2.py`

Test liên quan:

`test_api_register_does_not_expose_password`

**6. Bằng chứng**

![BUG-02 – API BUGGY trả về trường password](images/bug-02-register-password.png)

---

### BUG-03: Người dùng đã đăng nhập không truy cập được trang tài khoản

**Bug ID:** BUG-03  
**Module:** Authentication / Account  
**Severity:** High  
**Environment:** BUGGY

**1. Mô tả lỗi**

Sau khi thực hiện đăng nhập, hệ thống BUGGY không duy trì trạng thái xác thực đúng cách. Khi truy cập trang tài khoản, người dùng bị chuyển về trang đăng nhập.

**2. Các bước tái hiện**

1. Thiết lập môi trường BUGGY:

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
```

2. Chạy test:

```powershell
pytest tests/ui/test_sprint2.py::test_ui_authenticated_user_can_open_account -vv -s
```

3. Quan sát kết quả đăng nhập và điều hướng đến trang Account.

**3. Kết quả mong đợi**

- Người dùng đăng nhập thành công.
- Hệ thống duy trì trạng thái đăng nhập.
- Người dùng có thể truy cập trang My account.
- Menu người dùng hiển thị tài khoản QA Bot.

**4. Kết quả thực tế**

Test thất bại với thông báo:

```text
AssertionError:
Locator expected to have text 'My account'

Actual value: None
```

Aria snapshot cho thấy giao diện vẫn hiển thị:

```text
heading "Login"
menuitem "Sign in"
```

Người dùng bị đưa trở lại trang đăng nhập thay vì trang tài khoản.

Để đối chiếu, cùng test này trên PROD đã chạy thành công:

```text
1 passed in 11.26s
```

**5. Test phát hiện lỗi**

File:

`tests/ui/test_sprint2.py`

Test:

`test_ui_authenticated_user_can_open_account`

**6. Bằng chứng**

![BUG-03 – Authentication thất bại trên BUGGY](images/bug-03-authentication.png)

---

### BUG-04: Tổng tiền của dòng sản phẩm trong giỏ hàng hiển thị sai

**Bug ID:** BUG-04  
**Module:** Shopping Cart / Checkout  
**Severity:** High  
**Environment:** BUGGY

**1. Mô tả lỗi**

Khi thêm sản phẩm vào giỏ hàng với số lượng lớn hơn 1, tổng tiền của dòng sản phẩm hiển thị không chính xác.

**2. Các bước tái hiện**

1. Truy cập website BUGGY.
2. Tìm sản phẩm Claw Hammer.
3. Mở trang chi tiết sản phẩm.
4. Nhập số lượng 10.
5. Nhấn Add to cart.
6. Mở Shopping Cart.
7. Quan sát cột Quantity, Price và Total.

**3. Kết quả mong đợi**

Với thông tin:

- Sản phẩm: Claw Hammer.
- Số lượng: 10.
- Đơn giá: $11.48.

Tổng tiền dòng sản phẩm phải là:

```text
10 × 11.48 = $114.80
```

**4. Kết quả thực tế**

Giao diện BUGGY hiển thị:

| Thành phần | Giá trị |
|---|---:|
| Quantity | 10 |
| Price | $11.48 |
| Total của dòng sản phẩm | $00.00 |
| Tổng tiền giỏ hàng | $114.80 |

Tổng tiền toàn giỏ hàng đúng nhưng tổng tiền dòng sản phẩm hiển thị sai.

**5. Test phát hiện lỗi**

File liên quan:

`tests/bdd/test_cart_bdd.py`

Scenario liên quan:

`test_shopper_adds_a_product_to_the_shopping_cart`

Cần bảo đảm assertion kiểm tra cả line total và cart total khi chạy trên BUGGY.

**6. Bằng chứng**

![BUG-04 – Tổng tiền dòng sản phẩm hiển thị $00.00](images/bug-04-cart-line-total.png)

---

### BUG-05: Hiển thị thông báo lỗi dù sản phẩm đã được thêm vào giỏ hàng thành công

**Bug ID:** BUG-05  
**Module:** Add to Cart / User Feedback  
**Severity:** Medium  
**Environment:** BUGGY

**1. Mô tả lỗi**

Sau khi người dùng nhấn nút Add to cart, hệ thống BUGGY hiển thị thông báo lỗi mặc dù sản phẩm vẫn được thêm vào giỏ hàng.

Điều này khiến người dùng hiểu nhầm rằng thao tác thêm sản phẩm đã thất bại.

**2. Các bước tái hiện**

1. Truy cập website BUGGY.
2. Tìm sản phẩm Claw Hammer.
3. Mở trang chi tiết sản phẩm.
4. Chọn số lượng sản phẩm.
5. Nhấn Add to cart.
6. Quan sát thông báo trên giao diện.
7. Mở giỏ hàng để kiểm tra sản phẩm.

**3. Kết quả mong đợi**

- Sản phẩm được thêm vào giỏ hàng.
- Hệ thống hiển thị thông báo thành công.
- Số lượng giỏ hàng được cập nhật chính xác.

**4. Kết quả thực tế**

Website hiển thị thông báo:

```text
Oeps, something went wrong.
```

Tuy nhiên, khi mở giỏ hàng, sản phẩm Claw Hammer vẫn xuất hiện với số lượng 10.

Như vậy, thông báo hiển thị không phản ánh đúng kết quả thao tác của người dùng.

**5. Test phát hiện lỗi**

File liên quan:

`tests/ui/test_smoke.py`

Test:

`test_smoke_add_claw_hammer_quantity_three`

Cần kiểm tra nội dung thông báo thành công thay vì chỉ kiểm tra sự xuất hiện của thông báo.

**6. Bằng chứng**

![BUG-05 – Thông báo lỗi khi thêm sản phẩm vào giỏ hàng](images/bug-05-add-to-cart-error.png)

---

## 5. Tổng kết

Qua quá trình kiểm thử phiên bản BUGGY và đối chiếu với PROD, nhóm ghi nhận 5 lỗi thuộc các chức năng quan trọng của ứng dụng.

| Bug ID | Chức năng | Kết quả |
|---|---|---|
| BUG-01 | Product Search API | Failed on BUGGY |
| BUG-02 | User Registration API | Failed on BUGGY |
| BUG-03 | Authentication | Failed on BUGGY |
| BUG-04 | Shopping Cart | Reproduced manually |
| BUG-05 | Add to Cart | Reproduced manually |

### Kết luận

Các lỗi được phát hiện ảnh hưởng đến:
- Độ chính xác của chức năng tìm kiếm.
- Bảo mật thông tin người dùng.
- Khả năng xác thực và duy trì phiên đăng nhập.
- Độ chính xác của thông tin thanh toán.
- Trải nghiệm người dùng khi thao tác với giỏ hàng.

Nhóm đề xuất khắc phục các lỗi trên và thực hiện kiểm thử hồi quy lại trên cả PROD và BUGGY sau khi có bản sửa lỗi.

**End of Bug Report.**