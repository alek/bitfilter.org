// Sound, but rejected by today's borrow checker; accepted by Polonius (-Zpolonius on nightly).
use std::collections::HashMap;
fn get_default(map: &mut HashMap<u32, String>, key: u32) -> &mut String {
    match map.get_mut(&key) {
        Some(v) => v,
        None => {
            map.insert(key, String::new());
            map.get_mut(&key).unwrap()
        }
    }
}
fn main() { let mut m = HashMap::new(); get_default(&mut m, 1).push('x'); println!("{:?}", m); }
