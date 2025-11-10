# Database Viewer Script
# Script untuk menampilkan isi database instance/images.db

from app import create_app, db
from app.models import Image
from tabulate import tabulate

def display_database():
    """Menampilkan isi database dalam format tabel yang rapi"""
    app = create_app()

    with app.app_context():
        try:
            # Test koneksi database
            from sqlalchemy import text
            with db.engine.connect() as conn:
                conn.execute(text('SELECT 1'))
            print("✓ Database Terhubung: instance/images.db")

            # Periksa tabel
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()
            print(f"✓ Tabel tersedia: {tables}")

            # Ambil semua data
            images = Image.query.order_by(Image.process_date.desc()).all()
            total_images = len(images)

            print(f"\n📊 Total Gambar: {total_images}")
            print("=" * 80)

            if total_images > 0:
                # Format data untuk tabel
                table_data = []
                for img in images:
                    table_data.append([
                        img.id,
                        img.original_name,
                        img.processed_name,
                        img.filter_type,
                        img.process_date.strftime('%Y-%m-%d %H:%M:%S'),
                        f"{img.file_size} bytes" if img.file_size else "N/A"
                    ])

                # Tampilkan dalam format tabel
                headers = ['ID', 'Original Name', 'Processed Name', 'Filter Type', 'Process Date', 'File Size']
                print(tabulate(table_data, headers=headers, tablefmt='grid'))

                # Statistik tambahan
                print(f"\n📈 Statistik Filter:")
                from sqlalchemy import func
                filter_stats = db.session.query(
                    Image.filter_type,
                    func.count(Image.id).label('count')
                ).group_by(Image.filter_type).all()

                for stat in filter_stats:
                    print(f"   • {stat[0]}: {stat[1]} gambar")

            else:
                print("📝 Database kosong. Tidak ada data gambar.")
                print("\n💡 Cara mengisi database:")
                print("   1. Jalankan aplikasi: python run.py")
                print("   2. Upload gambar via: http://localhost:5000/process")
                print("   3. Atau jalankan: python init_db.py")

        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == '__main__':
    display_database()