import os
import binascii
import tkinter as tk
from tkinter import filedialog, messagebox

import cv2
import numpy as np
from PIL import Image, ExifTags
import matplotlib.pyplot as plt
from scipy.stats import chi2

BS = 100                                   # số pixel trong một khối
KENH = {"Blue": 0, "Green": 1, "Red": 2}   # OpenCV đọc ảnh theo thứ tự BGR
FT = [("Image files", "*.png *.bmp *.jpg *.jpeg"), ("All files", "*.*")]


# ===================== CÁC HÀM XỬ LÝ =====================
def doc_anh(path):
    img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Không đọc được ảnh: {os.path.basename(path)}")
    return img


def calculate_mse(a, b):
    return float(np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2))


def calculate_psnr(mse):
    return float("inf") if mse == 0 else 10 * np.log10(255 ** 2 / mse)


def calculate_entropy(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).ravel()
    hist = hist / hist.sum()
    hist = hist[hist > 0]
    return float(-np.sum(hist * np.log2(hist)))


def thong_ke_khoi(img, k):
    """Trung bình LSB và entropy LSB của từng khối BS pixel (kênh k)."""
    bits = img[:, :, k].ravel() & 1
    n = bits.size // BS
    p = bits[:n * BS].reshape(n, BS).mean(axis=1)
    pc = np.clip(p, 1e-12, 1 - 1e-12)
    return p, -pc * np.log2(pc) - (1 - pc) * np.log2(1 - pc)


def chi_square_lsb(values):
    """Chi-square trên các cặp (2i, 2i+1). Trả về (chi2, p-value)."""
    h = np.bincount(values, minlength=256).astype(np.float64)
    y = (h[0::2] + h[1::2]) / 2
    m = y > 0
    stat = np.sum((h[0::2][m] - y[m]) ** 2 / y[m])
    return float(stat), float(chi2.sf(stat, m.sum() - 1))


def tim_ket_thuc(data):
    """Trả về (định dạng, vị trí kết thúc ảnh) theo magic number."""
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        pos = 8
        while pos + 12 <= len(data):
            length = int.from_bytes(data[pos:pos + 4], "big")
            loai = data[pos + 4:pos + 8]
            pos += 12 + length
            if loai == b"IEND":
                return "PNG", pos
        return "PNG", None
    if data.startswith(b"\xff\xd8\xff"):
        pos = 2
        while pos + 4 <= len(data) and data[pos] == 0xFF:
            marker = data[pos + 1]
            length = int.from_bytes(data[pos + 2:pos + 4], "big")
            if marker == 0xDA:   # bắt đầu dữ liệu nén -> tìm EOI (FF D9)
                end = data.find(b"\xff\xd9", pos + 2 + length)
                return "JPEG", (end + 2 if end != -1 else None)
            pos += 2 + length
        return "JPEG", None
    if data.startswith(b"BM"):
        return "BMP", None
    if data.startswith(b"GIF8"):
        return "GIF", None
    return "Không xác định", None


DUOI = {"PNG": [".png"], "JPEG": [".jpg", ".jpeg"], "BMP": [".bmp"], "GIF": [".gif"]}


# ===================== HÀM HỖ TRỢ GIAO DIỆN =====================
def ghi(s=""):
    text_area.insert(tk.END, s + "\n")
    text_area.see(tk.END)


def gach():
    ghi("-" * 60)


def xoa_ket_qua():
    text_area.delete("1.0", tk.END)


def chon_cap(t1="Chọn ảnh gốc", t2="Chọn ảnh nghi vấn"):
    p1 = filedialog.askopenfilename(title=t1, filetypes=FT)
    p2 = filedialog.askopenfilename(title=t2, filetypes=FT) if p1 else ""
    if not (p1 and p2):
        return None
    try:
        return doc_anh(p1), doc_anh(p2), p1, p2
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
        return None


# ===================== 1. METADATA =====================
def kiem_tra_metadata():
    path = filedialog.askopenfilename(title="Chọn ảnh cần kiểm tra Metadata", filetypes=FT)
    if not path:
        return
    try:
        with Image.open(path) as img:
            ghi(f"[+] Metadata của file: {os.path.basename(path)}")
            ghi(f"Kích thước: {img.width}x{img.height} | Định dạng: {img.format} | Chế độ màu: {img.mode}")
            exif = img.getexif()
            if exif:
                for tag_id, value in exif.items():
                    ghi(f"{ExifTags.TAGS.get(tag_id, tag_id)}: {repr(value)[:100]}")
            else:
                ghi("Không có Exif chuẩn.")
            for k, v in img.info.items():
                ghi(f"{k}: {repr(v)[:100]}")
        gach()
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể đọc metadata: {e}")


# ===================== 2. CẤU TRÚC TỆP =====================
def kiem_tra_cau_truc():
    path = filedialog.askopenfilename(title="Chọn file cần kiểm tra cấu trúc", filetypes=FT)
    if not path:
        return
    try:
        with open(path, "rb") as f:
            data = f.read()
        ext = os.path.splitext(path)[1].lower()
        file_type, ket_thuc = tim_ket_thuc(data)

        ghi(f"[+] Cấu trúc file: {os.path.basename(path)}")
        ghi(f"16 byte đầu (hex): {binascii.hexlify(data[:16]).decode('ascii')}")
        ghi(f"Kiểu file (magic number): {file_type} | Phần mở rộng: {ext} | Kích thước: {len(data)} bytes")

        bat_thuong = False
        if file_type in DUOI and ext not in DUOI[file_type]:
            bat_thuong = True
            ghi(f"CẢNH BÁO: magic number là {file_type} nhưng phần mở rộng là {ext}")
        if file_type == "Không xác định":
            bat_thuong = True
            ghi("CẢNH BÁO: header lạ, không khớp định dạng ảnh phổ biến")
        if ket_thuc is not None and len(data) > ket_thuc:
            bat_thuong = True
            ghi(f"CẢNH BÁO: có {len(data) - ket_thuc} byte nằm sau dấu kết thúc ảnh")
            ghi(f"Nội dung phần dư: {data[ket_thuc:ket_thuc + 60].decode('ascii', errors='replace')!r}")
        if not bat_thuong:
            ghi("Không phát hiện bất thường về cấu trúc.")
        gach()
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể kiểm tra cấu trúc: {e}")


# ===================== 3. SO SÁNH VỚI ẢNH GỐC =====================
def so_sanh_anh():
    kq = chon_cap()
    if not kq:
        return
    img1, img2, p1, p2 = kq
    if img1.shape != img2.shape:
        messagebox.showerror("Lỗi", "Kích thước hai ảnh không khớp!")
        return

    codes = {"Gray": cv2.COLOR_BGR2GRAY, "HSV": cv2.COLOR_BGR2HSV, "Lab": cv2.COLOR_BGR2LAB}
    s1 = {"RGB": img1, **{k: cv2.cvtColor(img1, c) for k, c in codes.items()}}
    s2 = {"RGB": img2, **{k: cv2.cvtColor(img2, c) for k, c in codes.items()}}

    ghi("[+] MSE / PSNR giữa hai ảnh theo không gian màu:")
    for ten in s1:
        mse = calculate_mse(s1[ten], s2[ten])
        psnr = calculate_psnr(mse)
        ghi(f"- {ten:5s}: MSE = {mse:.6f} | PSNR = {'vô cùng' if np.isinf(psnr) else f'{psnr:.2f} dB'}")

    changed = np.any(cv2.absdiff(img1, img2) > 0, axis=2)
    n = int(changed.sum())
    ghi(f"Số pixel bị thay đổi: {n} / {changed.size} ({n / changed.size:.2%})")
    gach()

    fig, axes = plt.subplots(2, 4, figsize=(12, 6))
    fig.canvas.manager.set_window_title("So sánh ảnh gốc và ảnh nghi vấn")
    for i, ten in enumerate(["Gray", "HSV", "Lab"]):
        cmap = "gray" if ten == "Gray" else None
        a, b = axes.ravel()[2 * i], axes.ravel()[2 * i + 1]
        a.imshow(s1[ten], cmap=cmap); a.set_title(f"{ten} (Gốc)")
        b.imshow(s2[ten], cmap=cmap); b.set_title(f"{ten} (Giấu tin)")
    axes[1, 2].imshow(changed, cmap="gray"); axes[1, 2].set_title("Pixel thay đổi (trắng)")
    for ax in axes.ravel():
        ax.axis("off")
    plt.tight_layout()
    plt.show()


# ===================== 4. MẶT PHẲNG LSB =====================
def mat_phang_lsb():
    kq = chon_cap()
    if not kq:
        return
    fig, axes = plt.subplots(2, 3, figsize=(12, 7))
    fig.canvas.manager.set_window_title("Mặt phẳng LSB")
    for r, (ten, img) in enumerate((("Ảnh gốc", kq[0]), ("Ảnh nghi vấn", kq[1]))):
        for c, (kenh, idx) in enumerate((("Red", 2), ("Green", 1), ("Blue", 0))):
            axes[r, c].imshow((img[:, :, idx] & 1) * 255, cmap="gray", interpolation="nearest")
            axes[r, c].set_title(f"{ten} - LSB {kenh}")
            axes[r, c].axis("off")
    plt.tight_layout()
    plt.show()


# ===================== 5. LSB VÀ ENTROPY =====================
def phan_tich_lsb_entropy():
    kq = chon_cap("Chọn ảnh gốc (Original Image)", "Chọn ảnh giấu tin (Modified Image)")
    if not kq:
        return
    img1, img2 = kq[0], kq[1]
    ten_kenh = kenh_var.get()
    avg1, ent1 = thong_ke_khoi(img1, KENH[ten_kenh])
    avg2, ent2 = thong_ke_khoi(img2, KENH[ten_kenh])

    ghi("[+] Shannon Entropy (ảnh xám):")
    ghi(f"- Ảnh gốc: {calculate_entropy(img1):.6f}\n- Ảnh giấu tin: {calculate_entropy(img2):.6f}")
    ghi(f"[+] Bit LSB kênh {ten_kenh} (khối {BS} pixel):")
    ghi(f"- Ảnh gốc: trung bình = {avg1.mean():.4f}, độ lệch chuẩn giữa các khối = {avg1.std():.4f}")
    ghi(f"- Ảnh giấu tin: trung bình = {avg2.mean():.4f}, độ lệch chuẩn giữa các khối = {avg2.std():.4f}")
    gach()

    fig, axes = plt.subplots(2, 2, figsize=(12, 7), sharex="col")
    fig.canvas.manager.set_window_title(f"Phân tích LSB kênh {ten_kenh}")
    for r, (ten, avg, ent) in enumerate((("Original Image", avg1, ent1), ("Modified Image", avg2, ent2))):
        axes[r, 0].plot(avg, "bo", markersize=2.5)
        axes[r, 0].set_title(f"{ten} - Trung bình LSB theo khối")
        axes[r, 0].set_ylabel("Average LSB per block"); axes[r, 0].set_ylim(0, 1)
        axes[r, 1].plot(ent, "ro", markersize=2.5)
        axes[r, 1].set_title(f"{ten} - Entropy LSB theo khối")
        axes[r, 1].set_ylabel("Entropy (bit)"); axes[r, 1].set_ylim(0, 1.05)
    axes[1, 0].set_xlabel("Block number")
    axes[1, 1].set_xlabel("Block number")
    plt.tight_layout()
    plt.show()


# ===================== 6. CHI-SQUARE =====================
def kiem_dinh_chi_square():
    paths = filedialog.askopenfilenames(title="Chọn 1 hoặc nhiều ảnh (nên chọn cả ảnh gốc để đối chiếu)",
                                        filetypes=FT)
    if not paths:
        return
    ghi("[+] Kiểm định Chi-square (p-value gần 1: nghi có nhúng LSB; gần 0: chưa thấy dấu hiệu)")
    for p in paths:
        try:
            img = doc_anh(p)
        except Exception as e:
            ghi(f"Lỗi khi đọc {os.path.basename(p)}: {e}")
            continue
        ghi(f"Ảnh: {os.path.basename(p)}")
        for ten, idx in KENH.items():
            stat, pv = chi_square_lsb(img[:, :, idx].ravel())
            ghi(f"  Kênh {ten:5s}: chi2 = {stat:.2f}, p-value = {pv:.6f}")
    ghi("(Chỉ rõ khi tin nhúng gần kín ảnh và bit 0/1 xấp xỉ ngang nhau, ví dụ tin đã mã hóa)")
    gach()


# ===================== GIAO DIỆN =====================
root = tk.Tk()
root.title("Steganography Analysis Tool")
root.geometry("1000x600")

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)
nut = [("Kiểm tra Metadata", kiem_tra_metadata), ("Kiểm tra cấu trúc", kiem_tra_cau_truc),
       ("So sánh ảnh gốc", so_sanh_anh), ("Mặt phẳng LSB", mat_phang_lsb),
       ("Phân tích LSB & Entropy", phan_tich_lsb_entropy), ("Chi-square", kiem_dinh_chi_square),
       ("Xóa kết quả", xoa_ket_qua)]
for i, (ten, ham) in enumerate(nut):
    tk.Button(frame_btn, text=ten, width=22, command=ham).grid(row=i // 4, column=i % 4, padx=4, pady=3)

frame_kenh = tk.Frame(root)
frame_kenh.pack()
tk.Label(frame_kenh, text="Kênh màu dùng cho phân tích LSB:").pack(side=tk.LEFT)
kenh_var = tk.StringVar(value="Blue")
for ten in KENH:
    tk.Radiobutton(frame_kenh, text=ten, variable=kenh_var, value=ten).pack(side=tk.LEFT, padx=6)

text_area = tk.Text(root, bg="#ffffe0", font=("Consolas", 11), height=20, width=100)
text_area.pack(padx=15, pady=8, fill=tk.BOTH, expand=True)

root.mainloop()
