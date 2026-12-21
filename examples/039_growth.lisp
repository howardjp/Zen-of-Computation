(defun largest-inputs (budget)
  (assert (and (integerp budget) (plusp budget)))
  (list budget (isqrt budget) (1- (integer-length budget))))

(let* ((old-budget (expt 2 20))
       (new-budget (* old-budget 1024))
       (old-sizes (largest-inputs old-budget))
       (new-sizes (largest-inputs new-budget)))
  (assert (equal old-sizes '(1048576 1024 20)))
  (assert (equal new-sizes '(1073741824 32768 30)))

  (dolist (budget (list 1 2 3 1000 old-budget new-budget))
    (destructuring-bind (linear quadratic exponential)
        (largest-inputs budget)
      (assert (and (<= linear budget) (< budget (1+ linear))))
      (assert (and (<= (expt quadratic 2) budget)
                   (< budget (expt (1+ quadratic) 2))))
      (assert (and (<= (expt 2 exponential) budget)
                   (< budget (expt 2 (1+ exponential)))))))

  (loop for label in '("linear" "quadratic" "exponential")
        for old-n in old-sizes
        for new-n in new-sizes
        do (format t "~12A ~13:D -> ~13:D~%" label old-n new-n)))
