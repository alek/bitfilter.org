// 8 threads add 1 to a shared counter N times each: Mutex, atomic fetch_add, and per-thread sums combined at the end.
use std::sync::{Arc, Mutex, atomic::{AtomicU64, Ordering}};
use std::{thread, time::Instant};
const T: usize = 8; const N: u64 = 2_000_000;
fn main() {
    for _ in 0..3 {
        let m = Arc::new(Mutex::new(0u64)); let t0 = Instant::now();
        let hs: Vec<_> = (0..T).map(|_| { let m = m.clone(); thread::spawn(move || for _ in 0..N { *m.lock().unwrap() += 1; }) }).collect();
        for h in hs { h.join().unwrap(); }
        let mutex = t0.elapsed().as_secs_f64(); assert_eq!(*m.lock().unwrap(), T as u64 * N);
        let a = Arc::new(AtomicU64::new(0)); let t0 = Instant::now();
        let hs: Vec<_> = (0..T).map(|_| { let a = a.clone(); thread::spawn(move || for _ in 0..N { a.fetch_add(1, Ordering::Relaxed); }) }).collect();
        for h in hs { h.join().unwrap(); }
        let atomic = t0.elapsed().as_secs_f64(); assert_eq!(a.load(Ordering::Relaxed), T as u64 * N);
        let t0 = Instant::now();
        let total: u64 = thread::scope(|s| { let hs: Vec<_> = (0..T).map(|_| s.spawn(|| { let mut c = 0u64; for _ in 0..N { c = std::hint::black_box(c + 1); } c })).collect(); hs.into_iter().map(|h| h.join().unwrap()).sum() });
        let local = t0.elapsed().as_secs_f64(); assert_eq!(total, T as u64 * N);
        println!("{mutex:.4} {atomic:.4} {local:.4}");
    }
}
