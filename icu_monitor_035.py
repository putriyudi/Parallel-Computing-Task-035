import multiprocessing
import time
import random

# TASK 1: Monitoring Vital Signs (Detak Jantung & Oksigen)
def monitor_vital_signs():
    print("[Task 1] Memulai monitoring tanda vital pasien...")
    for i in range(4):
        bpm = random.randint(70, 100)
        spo2 = random.randint(95, 99)
        print(f" -> [VITAL SCAN] Heart Rate: {bpm} BPM | SpO2: {spo2}%")
        time.sleep(1.2)
    print("[Task 1] Monitoring vital stabil.")


def kalkulasi_infus():
    print("[Task 2] Menghitung laju aliran infus berdasarkan data medis...")
    time.sleep(2.5) 
    print("[Task 2] Kalkulasi Selesai: Laju infus diatur pada 20ml/jam.")

def sync_data_perawat():
    print("[Task 3] Mengirimkan data real-time ke meja perawat...")
    time.sleep(1.5)
    print("[Task 3] Sinkronisasi Berhasil: Data terpampang di layar utama RS.")

if __name__ == "__main__":
    print("====================================================")
    print("   SISTEM MONITORING PASIEN ICU (PARALLEL COMPUTING) ")
    print("   NRP: 035 (TASK PARALLELISM CASE)                 ")
    print("====================================================\n")
    
    start_time = time.time()

    p1 = multiprocessing.Process(target=monitor_vital_signs)
    p2 = multiprocessing.Process(target=kalkulasi_infus)
    p3 = multiprocessing.Process(target=sync_data_perawat)

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    end_time = time.time()
    print("\n" + "="*52)
    print(f"Status Sistem: Semua tugas berjalan serentak.")
    print(f"Total Waktu Eksekusi: {end_time - start_time:.2f} detik")
    print("="*52)