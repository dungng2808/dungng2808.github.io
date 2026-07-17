# Nguyễn Tuấn Dũng - Software Engineering Portfolio

Portfolio giới thiệu 5 project được chọn từ Kì 4 đến Kì 9:

- Shoe E-commerce Platform - Java Servlet/JSP, JDBC và SQL Server.
- ChainStoresSalesManagement - hệ thống Java web cho vận hành chuỗi cửa hàng.
- Life Skills Management - ứng dụng C# WPF theo BLL/DAL/Repository.
- DERMORA - ASP.NET Core Razor Pages, AI services, payment và notification.
- ARROW - nghiên cứu sinh, sửa lỗi và đánh giá Java unit test bằng LLM.

## Chạy local

Yêu cầu Node.js 22 trở lên.

```bash
npm install
npm run dev
```

Kiểm tra bản production:

```bash
npm run build
npm test
```

`npm run build` tạo bản static tại `dist/client`, có thể đưa lên GitHub Pages.

## Publish public bằng GitHub Pages

Khuyến nghị tạo repository public tên chính xác `dungng2808.github.io`. Khi đó website sẽ có địa chỉ `https://dungng2808.github.io` và không bị thêm tên repository vào URL.

1. Trên GitHub, tạo repository mới tên `dungng2808.github.io`, chọn **Public** và không tạo README ban đầu.
2. Trong thư mục này, chạy các lệnh sau:

```powershell
git remote add github https://github.com/dungng2808/dungng2808.github.io.git
git push -u github main
```

3. Vào repository trên GitHub, mở **Settings > Pages**, tại **Build and deployment** chọn **GitHub Actions**.
4. Workflow có sẵn ở `.github/workflows/deploy-pages.yml` sẽ build và deploy tự động sau mỗi lần bạn `git push github main`.
5. Chờ workflow hoàn thành, sau đó mở `https://dungng2808.github.io`.

Nếu repository GitHub đã tồn tại hoặc bạn muốn dùng tên khác, hãy gửi URL repository cho mình để mình chỉnh base path cho đúng.

## PDF

Bản PDF để gửi CV nằm ở `output/pdf/nguyen-tuan-dung-portfolio.pdf`.
