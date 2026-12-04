# Qranty-Email - email lifecycle gói Free

Repo riêng (private) cho bộ email Qranty. Hiện chỉ có **19 file HTML gói Free**. **KHÔNG gửi email thật**: chưa có hệ thống gửi, job, DB hay log. Chưa nối Vercel/deploy.

## Cấu trúc
- `templates/free-lifecycle/` 19 file email (table layout, CSS inline, tối đa 600px, UTF-8, preheader ẩn, nút bulletproof có VML cho Outlook).
- `config.json`: giá theo tháng, hạn mức, kênh liên hệ, `logo_url`, mẫu UTM.
- `src/content.py`: nội dung từng email. `subjects.json`: tiêu đề + preheader từng email.
- `build.py`: dựng lại toàn bộ HTML từ `src/content.py` + `config.json`.
- `assets/qranty-logo.png`: logo PNG nền trong suốt, dựng từ logo ngang chính thức `qranty.com/fonts/qranty-logo.svg` (không vẽ lại). Gmail không hiển thị SVG nên cần PNG. Đây là đúng file đã dùng ở PR #4 của Qranty_LOCAL (đã đóng).
- `previews/anh/`: ảnh xem trước desktop/mobile (A3, A6c, B1, B2, B3, C1, C1 linh kiện, D1 3 trường hợp, D2).

## Đổi giá / liên hệ
Sửa `config.json`: giá ở `gia` (Startup, Plus, `startup_moi_ngay`), hạn mức ở `han_muc`, liên hệ ở `lien_he` (Zalo OA, số Hậu, email hỗ trợ, reply-to). Rồi chạy:
```
python3 build.py
```
HTML trong `templates/free-lifecycle/` được ghi đè.

## Logo
URL logo nằm ở `logo_url` trong `config.json`, không gõ cứng trong email. Giá trị hiện tại (`https://qranty.com/images/email/qranty-logo.png`) là **chỗ giữ tạm, chưa hoạt động**. Khi làm hệ thống gửi sẽ chọn chỗ host logo công khai (chưa quyết), rồi cập nhật `logo_url` và dựng lại.

## Dựng lại ảnh xem trước
`python3 build.py --preview` tạo thêm `previews/*.html` (dữ liệu mẫu, logo lấy từ `assets/`, có thanh tiêu đề). Mở các file này bằng Chromium/Chrome rồi chụp màn hình desktop (rộng ~1000px) và mobile (~390px). Repo chưa kèm script chụp ảnh tự động.

## 19 file (đề bài ghi 18, thực tế đếm ra 19)
V1 `v1-xac-thuc`, V2 `v2-sap-bi-xoa`, A1 `a1-chao-mung`, A2 `a2-tao-danh-muc`, A3 `a3-nhap-kho`, A4 `a4-in-qr`, A5 `a5-khach-dau-tien`, A6 `a6-dung-thu`, A6b `a6b-gioi-thieu-sua-chua`, A6c `a6c-gioi-thieu-ban-hang`, B1 `b1-sap-cham-han-muc`, B2 `b2-cham-han-muc`, B3 `b3-sales-goi`, C1 `c1-cho-ca-cua-hang`, C1 biến thể linh kiện `c1-linh-kien`, D1-TH1 `d1-sap-het-han`, D1-TH2 `d1-chua-kich-hoat`, D1-TH3 `d1-meo`, D2 `d2-xin-phan-hoi`.

## Biến
Giữ nguyên dạng `{{...}}`. Có trong tài liệu: name, shop, subdomain, link_dang_nhap, da_dung, han_muc, con_lai, so_bao_hanh_kich_hoat.
Đổi tên (QRA-41): `name` = họ tên chủ cửa hàng (trước là `ten`), `shop` = tên cửa hàng (trước là `cua_hang`), `phone` = số điện thoại/Zalo người liên hệ (mặc định 0917314687; dùng cho link `zalo.me/{{phone}}` và dòng ký tên B3). Dev tự thay giá trị khi gửi.
Tài liệu dùng nhưng chưa khai báo: link_xac_thuc, link_cai_dat, so_san_pham, ten_san_pham, so_hoa_don, so_phieu_sua, don_vi, ten_module, so_ngay, so_bh_sap_het_han, so_chua_kich_hoat.
DEV thêm: `link_huy_nhan` (chân trang email A-D). `email_key` được thay bằng mã thật lúc dựng (vd `a6b`, `d1-het-han`).

## Đã chốt (Hưng, 04/12/2026, QRA-36) và các câu đã đổi so với tài liệu gốc
1. **Giá theo tháng (chưa VAT), khớp qranty.com:** Startup 199.000đ/tháng, Plus 250.000đ/tháng. Nằm trong `config.json` (`gia`), sửa một chỗ là đổi toàn bộ.
   - A3 (lưu ý hạn mức): "...gói Startup cho 1.000 sản phẩm với giá ~~1.990.000đ/năm~~ **199.000đ/tháng** (chưa VAT)."
   - B1: "Gói Startup - ~~1.990.000đ/năm~~ **199.000đ/tháng** (chưa VAT), khoảng ~~5.500đ~~ **6.600đ** mỗi ngày:" (199.000 / 30 ngày ≈ 6.633, làm tròn 6.600; giá trị `startup_moi_ngay` trong config).
   - B2: "Nâng cấp lên Startup (~~1.990.000đ/năm~~ **199.000đ/tháng**, chưa VAT) để tạo tiếp ngay trong ngày:"
   - C1 và C1 biến thể linh kiện: "Giá ~~1.990.000đ/năm~~ **199.000đ/tháng** (chưa VAT). ... gói Plus: 5 tài khoản, 5.000 sản phẩm, ~~2.500.000đ/năm~~ **250.000đ/tháng** (chưa VAT)."
2. **Chân email A-D:** "Bạn nhận email này vì..." -> "**Anh/chị** nhận email này vì..." (khớp thân email).
3. **A6c:** "Ở đầu bán hàng, Bán hàng giúp gom việc..." -> "Ở **khâu** bán hàng, **tính năng** Bán hàng giúp gom việc bán và bảo hành về một chỗ:".
4. **Nội dung nháp đã duyệt:** preheader B3, thân D1 trường hợp 2 và 3. Đã bỏ nhãn "NHÁP DEV, chờ duyệt" trong HTML, ảnh xem trước, config và README.
5. **Giữ nguyên như tài liệu:** Startup sửa chữa "không giới hạn"; kênh liên hệ Zalo OA, Hậu 0917314687, quara@qranty.com.
6. **Logo:** PR 4 ở Qranty_LOCAL đã đóng (không merge); chuyển sang repo riêng này. Chỗ host logo công khai sẽ chọn khi làm hệ thống gửi.

## Việc cần làm trước khi gửi thật
- Logo: `logo_url` trong config hiện là giữ chỗ, cần đặt `assets/qranty-logo.png` lên URL công khai trước khi gửi thật.
- Link UTM: `utm_source=email&utm_medium=lifecycle&utm_campaign=<mã email>`, nối bằng `?` hoặc `&` tùy link (cấu hình ở `utm.noi`; `link_xac_thuc` đang giả định đã có query nên nối `&`). Link hủy nhận không gắn UTM.
- Chân trang A-D có "Hủy nhận email"; V1-V2 là email giao dịch, không có. Reply-to quara@qranty.com đặt ở phía hệ thống gửi.
- Dark mode: khai báo `color-scheme: light`, thẻ email nền trắng chữ tối nên không vỡ chữ khi client tự đảo màu. Chưa test trên Gmail/Outlook/iPhone Mail thật (chỉ kiểm bằng Chromium).
