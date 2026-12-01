<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <style>
        @page { size: 4in 6in; margin: 0; }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        html, body {
            margin: 0; padding: 0; width: 4in; height: 6in;
            font-family: Arial, Helvetica, sans-serif; color: #000; background: #fff;
        }
        .thermal-label {
            width: 4in; height: 6in; padding: 0.16in 0.18in 0.18in; overflow: hidden;
        }
        .brand {
            background: #1a1a1a; color: #fff; padding: 0.12in 0.12in 0.1in; margin: 0 0 0.18in;
        }
        .brand img { display: block; width: 100%; max-height: 0.58in; height: auto; }
        .brand-name { font-size: 16pt; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase; }
        .brand-name .u { border-bottom: 1.5pt solid #fff; padding-bottom: 1pt; }
        .brand-tag { margin-top: 5pt; font-size: 7pt; font-weight: 600; letter-spacing: 0.08em; color: #cfcfcf; text-transform: uppercase; }
        .barcode { text-align: center; margin-bottom: 0.1in; }
        .barcode img { display: block; width: 100%; max-height: 1.15in; height: 1.05in; margin: 0 auto; }
        .waybill { text-align: center; font-size: 15pt; font-weight: 700; margin-bottom: 0.22in; }
        .suite { font-size: 22pt; font-weight: 800; margin-bottom: 0.08in; }
        .name { font-size: 18pt; font-weight: 800; margin-bottom: 0.2in; }
        .meta { font-size: 12pt; line-height: 1.4; margin-bottom: 0.14in; word-wrap: break-word; }
        .tracking { font-size: 14pt; font-weight: 700; margin: 0.12in 0 0.2in; }
        .measures {
            border-top: 2pt solid #000; padding-top: 0.12in; margin-top: 0.1in;
            font-size: 14pt; font-weight: 700;
        }
    </style>
</head>
<body>
@php
    $logoPath = public_path('images/brand/worldwide-commerce-logo.png');
    $logoSrc = (is_file($logoPath))
        ? 'data:image/png;base64,'.base64_encode(file_get_contents($logoPath))
        : null;
    $fullName = trim((string) (@$package->first_name.' '.@$package->last_name));
@endphp
<div class="thermal-label">
    <div class="brand">
        @if($logoSrc)
            <img src="{{ $logoSrc }}" alt="Worldwide Commerce">
        @else
            <div class="brand-name">WORLDWIDE <span class="u">COMMERCE</span></div>
            <div class="brand-tag">International Business &amp; Logistics</div>
        @endif
    </div>
    <div class="barcode">
        <img src="{{ $package->barcodeImageBase64 }}" alt="Barcode Image">
    </div>
    <div class="waybill">{{ $package->waybill ?? 'N/A' }}</div>
    <div id="labelsuite" class="suite">{{ @$package->client_suite ?? 'N/A' }}</div>
    <div id="labelname" class="name">{{ $fullName !== '' ? $fullName : 'N/A' }}</div>
    <div id="labeldescription" class="meta"><strong>descripcion:</strong> {{ $package->description ?? 'N/A' }}</div>
    <div id="labeltracking" class="tracking">{{ $package->original_tracking ?? '' }}</div>
    <div class="measures">
        Peso: <span id="labelkg">{{ $package->grand_total ?? 0.0 }}</span>
        &nbsp;&nbsp;Volumen: <span id="labelcbm">{{ $package->kg ?? 0.0 }}</span>
    </div>
</div>
</body>
</html>
