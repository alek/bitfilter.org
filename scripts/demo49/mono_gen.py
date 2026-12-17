# Writes mono_{N}.rs for the monomorphization demo of article 3.01 (called by demo49.py).
import sys
def write(path, n):
    types = "\n".join(f"#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)] struct T{i}(u{[8,16,32,64][i%4]}, u{[64,32,16,8][i%4]});" for i in range(n))
    calls = "\n".join(f"    total += work(&mut (0..1000u64).map(|x| T{i}((x * 7919 % 251) as _, (x % 3) as _)).collect());" for i in range(n))
    open(path, "w").write(f"""{types}
#[inline(never)]
fn work<T: Ord + Clone + std::fmt::Debug>(v: &mut Vec<T>) -> usize {{
    v.sort(); v.dedup(); let s = format!("{{:?}}", v.first()); std::hint::black_box(v.len() + s.len())
}}
fn main() {{
    let mut total = 0usize;
{calls}
    println!("{{total}}");
}}
""")
