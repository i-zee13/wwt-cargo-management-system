<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <style>
        /* DomPDF: page size comes from setPaper([0,0,288,432]) — avoid extra body height */
        @page { margin: 0; }

        * { box-sizing: border-box; }

        html, body {
            margin: 0;
            padding: 0;
            font-family: DejaVu Sans, Arial, Helvetica, sans-serif;
            color: #000;
            background: #fff;
        }

        .thermal-label {
            width: 288pt;
            padding: 0 0 12pt;
            page-break-inside: avoid;
            page-break-after: avoid;
        }

        .brand {
            background: #1a1a1a;
            color: #fff;
            padding: 10pt 12pt;
            margin: 0 0 10pt;
            text-align: left;
            width: 288pt;
        }

        .brand img {
            display: block;
            margin: 0;
            width: 220pt;
            height: 38pt;
        }

        .brand-name {
            margin: 0;
            font-size: 14pt;
            font-weight: bold;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }

        .brand-tag {
            margin: 4pt 0 0;
            font-size: 7pt;
            letter-spacing: 0.06em;
            color: #cfcfcf;
            text-transform: uppercase;
        }

        .body {
            padding: 0 12pt;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        td {
            padding: 3pt 0;
            vertical-align: top;
        }

        .barcode {
            text-align: left;
            padding-bottom: 4pt;
        }

        .barcode img {
            display: block;
            margin: 0;
            width: 250pt;
            height: 55pt;
        }

        .waybill {
            text-align: left;
            font-size: 13pt;
            font-weight: bold;
            padding-bottom: 8pt;
        }

        .suite {
            font-size: 18pt;
            font-weight: bold;
            padding-bottom: 2pt;
        }

        .name {
            font-size: 15pt;
            font-weight: bold;
            padding-bottom: 8pt;
        }

        .meta {
            font-size: 10pt;
            line-height: 1.35;
            padding-bottom: 4pt;
            word-wrap: break-word;
        }

        .tracking {
            font-size: 12pt;
            font-weight: bold;
            padding: 6pt 0 8pt;
        }

        .measures {
            border-top: 1.5pt solid #000;
            padding-top: 8pt;
            font-size: 12pt;
            font-weight: bold;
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
    $description = \Illuminate\Support\Str::limit((string) (@$package->description ?? 'N/A'), 180, '…');
@endphp
    <div class="thermal-label">
        <div class="brand">
            @if($logoSrc)
                <img src="{{ $logoSrc }}" width="220" height="38" alt="Worldwide Commerce">
            @else
                <div class="brand-name">WORLDWIDE COMMERCE</div>
                <div class="brand-tag">International Business &amp; Logistics</div>
            @endif
        </div>

        <div class="body">
        <table>
            @if(!empty($package->barcodeImageBase64))
            <tr>
                <td class="barcode">
                    <img src="{{ $package->barcodeImageBase64 }}" width="250" height="55" alt="Barcode">
                </td>
            </tr>
            @endif
            <tr>
                <td class="waybill">{{ @$package->waybill ?? 'N/A' }}</td>
            </tr>
            <tr>
                <td class="suite">{{ @$package->client_suite ?? 'N/A' }}</td>
            </tr>
            <tr>
                <td class="name">{{ $fullName !== '' ? $fullName : 'N/A' }}</td>
            </tr>
            <tr>
                <td class="meta"><strong>descripcion:</strong> {{ $description }}</td>
            </tr>
            @if(!empty($package->original_tracking))
            <tr>
                <td class="tracking">{{ $package->original_tracking }}</td>
            </tr>
            @endif
            <tr>
                <td class="measures">
                    Peso: {{ @$package->grand_total ?? 0.0 }}
                    &nbsp;&nbsp;Volumen: {{ @$package->kg ?? 0.0 }}
                </td>
            </tr>
        </table>
        </div>
    </div>
</body>
</html>
