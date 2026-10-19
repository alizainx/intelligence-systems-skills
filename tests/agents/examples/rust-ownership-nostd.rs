struct Guard<'a>(&'a mut u32);
impl Drop for Guard<'_> { fn drop(&mut self) { *self.0 += 1; } }
fn main() {
    let mut drops = 0u32;
    { let _g = Guard(&mut drops); }
    assert_eq!(drops, 1);
    let v = vec![1u8, 2, 3];
    assert_eq!(v.get(3), None);
    assert_eq!(200u8.checked_add(100), None);
    println!("OK");
}
