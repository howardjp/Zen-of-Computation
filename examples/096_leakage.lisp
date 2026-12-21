(defun accuracy (training testing)
  (assert testing)
  (let ((learned (make-hash-table :test #'equal)))
    (dolist (record training)
      (setf (gethash (first record) learned) (third record)))
    (/ (loop for record in testing
             count (= (gethash (first record) learned 0)
                      (third record)))
       (length testing))))

(defun reader-ids (records)
  (remove-duplicates (mapcar #'first records) :test #'equal))

(let* ((readers '(("alder" 0) ("birch" 1) ("cedar" 0) ("dogwood" 1)
                  ("elm" 1) ("fir" 0) ("ginkgo" 1) ("holly" 0)
                  ("iris" 0) ("juniper" 1) ("kalmia" 0) ("larch" 1)))
       (records (loop for (reader label) in readers
                      append (loop for visit below 4
                                   collect (list reader visit label))))
       (row-train (remove-if-not (lambda (record) (< (second record) 3))
                                 records))
       (row-test (remove-if-not (lambda (record) (= (second record) 3))
                                records))
       (known-readers (mapcar #'first (subseq readers 0 8)))
       (group-train (remove-if-not
                     (lambda (record)
                       (member (first record) known-readers :test #'equal))
                     records))
       (group-test (remove-if
                    (lambda (record)
                      (member (first record) known-readers :test #'equal))
                    records)))
  (assert (null (intersection row-train row-test :test #'equal)))
  (assert (null (set-exclusive-or (reader-ids row-train)
                                   (reader-ids row-test) :test #'equal)))
  (assert (null (intersection (reader-ids group-train)
                               (reader-ids group-test) :test #'equal)))
  (assert (equal (list (length row-train) (length row-test)) '(36 12)))
  (assert (equal (list (length group-train) (length group-test)) '(32 16)))
  (assert (= (accuracy row-train row-test) 1))
  (assert (= (accuracy group-train group-test) 1/2))

  (format t "Separate rows, familiar readers: ~D%~%"
          (* 100 (accuracy row-train row-test)))
  (format t "Entirely new readers: ~D%~%"
          (* 100 (accuracy group-train group-test))))
