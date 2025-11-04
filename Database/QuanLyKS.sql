-- Tạo cơ sở dữ liệu DatPhong
CREATE DATABASE DatPhong;
GO

-- Sử dụng cơ sở dữ liệu DatPhong
USE DatPhong;
GO

CREATE TABLE UserInfo (
    UserID INT PRIMARY KEY IDENTITY(1,1),
    Username NVARCHAR(20) NOT NULL UNIQUE,
    Password NVARCHAR(20) NOT NULL
);

-- Bảng khách hàng
CREATE TABLE KhachHang (
    ID_KH NVARCHAR(5) PRIMARY KEY, -- Khóa chính
    Ten NVARCHAR(30) NOT NULL,     -- Tên khách hàng
    SDT NVARCHAR(10) NOT NULL,      -- Số điện thoại
    CCCD NVARCHAR(12) UNIQUE NOT NULL -- Căn cước công dân (duy nhất)
);
GO

-- Bảng phòng
CREATE TABLE Phong (
    SoPhong NVARCHAR(5) PRIMARY KEY, -- Khóa chính
    LoaiPhong NVARCHAR(10) NOT NULL,  -- Loại phòng (VIP, Standard)
	SoNgayDatPhong INT NOT NULL,
    Gia INT NOT NULL,                -- Giá phòng
	TongGiaPhong INT ,
    ID_KH_phong NVARCHAR(5),         -- Khóa ngoại đến bảng KhachHang
    FOREIGN KEY (ID_KH_phong) REFERENCES KhachHang(ID_KH) 
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
GO

-- Bảng đặt món
CREATE TABLE DatMon (
    ID_Mon INT PRIMARY KEY IDENTITY, -- Khóa chính tự động tăng
    LoaiMonAn NVARCHAR(20) NOT NULL, -- Loại món ăn
    TenMon NVARCHAR(50) NOT NULL,    -- Tên món
    SoLuong INT NOT NULL,            -- Số lượng
    GiaTien INT NOT NULL,            -- Giá tiền
	TongGiaMon INT ,
    ID_KH_DatMon NVARCHAR(5),       -- Khóa ngoại đến bảng KhachHang
    CONSTRAINT FK_DatMon_KhachHang FOREIGN KEY (ID_KH_DatMon) REFERENCES KhachHang(ID_KH)
);
GO

-- Bảng hóa đơn
CREATE TABLE HoaDon (
    ID_HoaDon INT PRIMARY KEY IDENTITY, -- ID hóa đơn
    ID_KH_HD NVARCHAR(5),              -- Khóa ngoại đến bảng KhachHang
    NgayLap DATE NOT NULL,              -- Ngày lập hóa đơn
    TongTien INT NOT NULL,              -- Tổng tiền hóa đơn
    FOREIGN KEY (ID_KH_HD) REFERENCES KhachHang(ID_KH)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
GO



-- Tạo view để tính tổng tiền hóa đơn
CREATE VIEW View_HoaDon AS
SELECT 
    kh.ID_KH AS ID_KH_HD,
    GETDATE() AS NgayLap,
    COALESCE(SUM(p.TongGiaPhong), 0) + COALESCE(SUM(dm.TongGiaMon), 0) AS TongTien
FROM KhachHang kh
LEFT JOIN Phong p ON kh.ID_KH = p.ID_KH_phong
LEFT JOIN DatMon dm ON kh.ID_KH = dm.ID_KH_DatMon
GROUP BY kh.ID_KH;

-- Tạo trigger tự động cập nhật bảng HoaDon
CREATE TRIGGER trg_UpdateHoaDon
ON Phong
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    UPDATE HoaDon
    SET TongTien = (
        SELECT 
            COALESCE(SUM(p.TongGiaPhong), 0) + COALESCE(SUM(dm.TongGiaMon), 0)
        FROM KhachHang kh
        LEFT JOIN Phong p ON kh.ID_KH = p.ID_KH_phong
        LEFT JOIN DatMon dm ON kh.ID_KH = dm.ID_KH_DatMon
        WHERE kh.ID_KH = HoaDon.ID_KH_HD
    )
    WHERE HoaDon.ID_KH_HD IN (
        SELECT DISTINCT ID_KH_phong FROM inserted
        UNION
        SELECT DISTINCT ID_KH_phong FROM deleted
    );
END;
GO
-- Tạo trigger tự động cập nhật bảng TongGiaPhong
CREATE TRIGGER trg_UpdateTongGiaPhong
ON Phong
AFTER INSERT, UPDATE
AS
BEGIN
    UPDATE Phong
    SET TongGiaPhong = Gia * SoNgayDatPhong
    WHERE SoPhong IN (SELECT DISTINCT SoPhong FROM inserted);
END;
GO

-- Tạo trigger tự động cập nhật bảng TongGiaMon
CREATE TRIGGER trg_UpdateTongGiaMon
ON DatMon
AFTER INSERT, UPDATE
AS
BEGIN
    UPDATE DatMon
    SET TongGiaMon = GiaTien * SoLuong
    WHERE ID_Mon IN (SELECT DISTINCT ID_Mon FROM inserted);
END;
GO


-- Cập nhật bảng HoaDon để chèn hóa đơn
INSERT INTO HoaDon (ID_KH_HD, NgayLap, TongTien)
SELECT ID_KH_HD, NgayLap, TongTien FROM View_HoaDon;
-- Hoàn thành!

select* from Phong
select* from KhachHang
select* from DatMon
select* from HoaDon
select* from View_HoaDon
select* from UserInfo

DROP TABLE Phong
DROP TABLE DatMon
DROP TABLE KhachHang
DROP TABLE HoaDon


-- Thêm tài khoản mẫu
INSERT INTO UserInfo (Username, Password)
VALUES 
('admin', '123'),
('user', '111');


DROP TABLE UserInfo



