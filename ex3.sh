#!/bin/bash

OUTPUT_FILE="system_health.txt"

{
    echo "====================================="
    echo "Raport Sanatate Sistem"
    echo "====================================="
    echo ""
    
    # Curatare cache
    echo "[1] Curatare cache APT..."
    sudo apt clean 2>/dev/null
    echo "Cache curatat"
    echo ""
    
    # Verificare pachete broken
    echo "[2] Verificare pachete broken..."
    dpkg_check=$(sudo dpkg --audit)
    if [ -z "$dpkg_check" ]; then
        echo "Nu exista pachete broken"
    else
        echo "Pachete broken gasite:"
        echo "$dpkg_check"
    fi
    echo ""
    
    # Verificare apt
    echo "[3] Verificare dependente..."
    sudo apt-get check
    echo ""
    
} > "$OUTPUT_FILE"

echo "Verificare completa! Rezultate salvate in $OUTPUT_FILE"