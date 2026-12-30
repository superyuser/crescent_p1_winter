# Reproduce the 21F CAM check

Set P to the absolute path of the hardware directory. The export code converts the local footprint prefix back to the vendor package identifiers before comparing the BOM and raw positions. With KiCad 10.0.8, standard libraries and KiCad Python bindings available, run the commands below in a fresh copy of this folder. Leave Python assertions active.

    export P=/absolute/path/to/crescent_p1_winter/hardware
    (cd "$P" && sha256sum -c Manifest.sha256)
    bash export.sh
    /usr/bin/python3 centers.py
    python3 visual.py > review/Readback.txt

The last command imports readback.py and prepare.py. Zip the contents of upload/rigid and upload/F1 separately, each with no parent folder. Use the two single-board CSV files directly under upload. Keep the reference count at 66. For a one-up carrier, choose assembly quantity three when quoting. Confirm the count is in finished boards. The raw main/ paste includes C17 and C18 and the raw position CSV uses the J2 footprint origin. The processed files remove those DNP paste apertures and correct J2. Export timestamps change the file hashes. The comparison against 21E in the delivered review is a separate historical check.
