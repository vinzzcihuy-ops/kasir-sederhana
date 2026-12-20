name: Build APK

on:
  push:
    branches: [main, master]
  workflow_dispatch:

jobs:
  build-apk:
    runs-on: ubuntu-latest
    timeout-minutes: 60
    steps:
      - name: Ambil kode
        uses: actions/checkout@v4

      - name: Pasang Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Pasang Java 17
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "17"

      - name: Pasang Flet
        run: pip install "flet==1.1.4" "flet-cli==1.1.4"

      - name: Build APK
        run: flet build apk --yes --verbose

      - name: Simpan APK
        uses: actions/upload-artifact@v4
        with:
          name: kasir-apk
          path: build/apk
          if-no-files-found: error
