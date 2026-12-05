from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


class Penyakit:
    nama_rumah_sakit = "RS Bhayangkara "
    jumlah_pasien = 0
    daftar_pasien = []

    def __init__(self, nama_pasien, umur, nama_penyakit):
        self.nama_pasien = nama_pasien
        self.umur = umur
        self.nama_penyakit = nama_penyakit

        Penyakit.jumlah_pasien += 1
        Penyakit.daftar_pasien.append(self)

    def tampilkan_data(self):
        print("Rumah Sakit :", Penyakit.nama_rumah_sakit)
        print("Nama Pasien :", self.nama_pasien)
        print("Umur        :", self.umur)
        print("Penyakit    :", self.nama_penyakit)

    def ke_baris_tabel(self):
        return [self.nama_pasien, str(self.umur), self.nama_penyakit]

    @classmethod
    def export_ke_pdf(cls, filename="data_pasien.pdf"):
        doc = SimpleDocTemplate(filename, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []

        story.append(Paragraph(cls.nama_rumah_sakit, styles["Title"]))
        story.append(Paragraph("Data Pasien", styles["Heading2"]))
        story.append(Spacer(1, 12))

        data_tabel = [["Nama Pasien", "Umur", "Penyakit"]]
        for pasien in cls.daftar_pasien:
            data_tabel.append(pasien.ke_baris_tabel())

        tabel = Table(data_tabel, colWidths=[160, 80, 180])
        tabel.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#A1C0F7")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
        ]))
        story.append(tabel)

        story.append(Spacer(1, 16))
        story.append(Paragraph(f"Jumlah Pasien: {cls.jumlah_pasien}", styles["Normal"]))

        doc.build(story)
        print(f"PDF berhasil dibuat: {filename}")


pasien1 = Penyakit("Gerald", 25, "Demam Berdarah")
pasien2 = Penyakit("Esther", 21, "Influenza")
pasien3 = Penyakit("Kevin", 22, "Malaria")


print("=== DATA PASIEN 1 ===")
pasien1.tampilkan_data()

print("\n=== DATA PASIEN 2 ===")
pasien2.tampilkan_data()

print("\n=== DATA PASIEN 3 ===")
pasien3.tampilkan_data()

print("\nJumlah Pasien:", Penyakit.jumlah_pasien)
Penyakit.export_ke_pdf("data_pasien.pdf")
