use std::mem::{size_of, align_of};
use std::num::NonZeroU32;
use std::sync::{Arc, Mutex};
use std::fmt::Debug;
#[allow(dead_code)] enum Three { A, B, C }
#[allow(dead_code)] struct S { a: u8, b: u32, c: u8 }
#[allow(dead_code)] #[repr(C)] struct SC { a: u8, b: u32, c: u8 }
macro_rules! row { ($($t:ty),*) => { $( println!("{}\t{}\t{}", stringify!($t), size_of::<$t>(), align_of::<$t>()); )* } }
fn main() {
    row!(u8, bool, Option<bool>, Option<Option<bool>>, char, Option<char>, u32, Option<u32>, NonZeroU32, Option<NonZeroU32>,
         &u8, Option<&u8>, Box<u8>, Option<Box<u8>>, &str, &[u8], String, Option<String>, Vec<u8>, Option<Vec<u8>>,
         Three, Option<Three>, S, SC, Box<dyn Fn()>, &dyn Debug, Result<u32, ()>, Result<(), Box<dyn std::error::Error>>,
         Arc<Mutex<u64>>, Mutex<u64>, std::time::Duration, Option<std::time::Duration>);
}
