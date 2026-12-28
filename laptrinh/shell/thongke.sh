#!/bin/bash

# Khai bao duong dan file
FILE=~/hangahu_2400323/Hoso/tailieu/tonghop.csv

# Kiem tra file ton tai
if [ -f "$FILE" ]; then
    echo "Tong so dong:"
    wc -l < "$FILE"

    echo "Tong so tu:"
    wc -w < "$FILE"
else
    echo "Khong tim thay file tonghop.csv"
fi

