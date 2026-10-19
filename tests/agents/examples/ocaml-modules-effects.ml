module type STACK = sig type 'a t val empty : 'a t val push : 'a -> 'a t -> 'a t val pop : 'a t -> ('a * 'a t) option end
module S : STACK = struct
  type 'a t = 'a list
  let empty = []
  let push x s = x :: s
  let pop = function [] -> None | x :: r -> Some (x, r)
end
let () =
  assert (S.pop S.empty = None);
  assert (S.pop (S.push 1 S.empty) = Some (1, S.empty));
  print_endline "OK"
