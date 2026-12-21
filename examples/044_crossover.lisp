(defun quadratic-cost (n)
  (* n n))

(defun linear-cost (n &key (setup 0))
  (+ setup (* 100 n)))

(assert (loop for n from 1 below 100
              always (< (quadratic-cost n) (linear-cost n))))
(assert (= (quadratic-cost 100) (linear-cost 100)))
(assert (> (quadratic-cost 101) (linear-cost 101)))
(assert (< (quadratic-cost 161) (linear-cost 161 :setup 10000)))
(assert (> (quadratic-cost 162) (linear-cost 162 :setup 10000)))

(dolist (n '(1 10 50 100 200 1000))
  (let* ((a (quadratic-cost n))
         (b (linear-cost n))
         (winner (cond ((= a b) "equal")
                       ((< a b) "A")
                       (t "B"))))
    (format t "~4D items: A=~9:D B=~9:D lower=~A~%"
            n a b winner)))
