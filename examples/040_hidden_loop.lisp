(defun duplicate-with-count (numbers)
  (let ((items (coerce numbers 'vector))
        (comparisons 0))
    (dotimes (i (length items) (values nil comparisons))
      (dotimes (j i)
        (incf comparisons)
        (when (eql (aref items i) (aref items j))
          (return-from duplicate-with-count
            (values t comparisons)))))))

(defun duplicate-with-table (numbers)
  (let ((seen (make-hash-table :test #'eql)))
    (dolist (number numbers nil)
      (multiple-value-bind (stored present-p) (gethash number seen)
        (declare (ignore stored))
        (when present-p
          (return-from duplicate-with-table t)))
      (setf (gethash number seen) t))))

(dolist (numbers '(() (7) (4 7 4) (8 8 8) (1 2 3)))
  (assert (eql (duplicate-with-count numbers)
               (duplicate-with-table numbers))))

(assert (equal (multiple-value-list (duplicate-with-count '(4 7 4)))
               '(t 2)))
(assert (equal (multiple-value-list (duplicate-with-count '(8 8 8)))
               '(t 1)))

(dolist (n '(0 1 10 100 1000))
  (let ((numbers (loop for i below n collect i)))
    (multiple-value-bind (duplicate-p comparisons)
        (duplicate-with-count numbers)
      (assert (not duplicate-p))
      (assert (not (duplicate-with-table numbers)))
      (assert (= comparisons (/ (* n (1- n)) 2)))
      (format t "~4D distinct values: ~7:D comparisons~%"
              n comparisons))))
