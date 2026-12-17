use std::{rc::Rc, thread};
fn main() {
    let v = Rc::new(5);
    let h = thread::spawn(move || println!("{}", v));
    h.join().unwrap();
}
