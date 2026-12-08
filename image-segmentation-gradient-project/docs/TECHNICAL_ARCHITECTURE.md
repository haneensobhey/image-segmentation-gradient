# Technical Architecture

## Layering
1. **Input boundary:** Nada loads and validates images.
2. **Processing layer:** Zahraa adds noise; Rayan denoises; Roqa analyzes/equalizes histograms.
3. **Algorithm layer:** Amira, Asmaa, and Sadoo produce edge maps.
4. **Evaluation layer:** Amal compares outputs and computes optional metrics.
5. **Application layer:** Haneen orchestrates CLI pipeline; Rana provides GUI.
6. **Tests:** pytest validates modules and integration independently.

## Data flow
```mermaid
flowchart TD
    A[Local image] --> B[Nada: load and grayscale]
    B --> C{Optional equalization}
    C --> D{Optional noise}
    D --> E{Optional denoising}
    E --> F[Amira: Sobel]
    E --> G[Asmaa: Prewitt]
    E --> H[Sadoo: LoG]
    F --> I[Amal: comparison]
    G --> I
    H --> I
    I --> J[GUI display / save]
    I --> K[Metrics if aligned ground truth exists]
    J --> L[Haneen: integrated application]
```

## Dependency diagram
```mermaid
flowchart LR
    P[preprocessing.py] --> N[noise.py]
    P --> D[denoising.py]
    P --> H[histogram.py]
    P --> S[sobel.py]
    P --> W[prewitt.py]
    P --> L[log.py]
    S --> C[comparison.py]
    W --> C
    L --> C
    N --> M[main.py]
    D --> M
    H --> M
    C --> M
    M --> G[GUI / CLI]
    S --> G
    W --> G
    L --> G
```

## Integration rules
- Imports use absolute package paths beginning with `src.`.
- Run commands from repository root.
- `src/algorithms` may import shared validation but never GUI.
- `src/evaluation` may call algorithms; algorithms must not import evaluation.
- GUI and main are outer layers and may call inward modules.
- No module imports `src.main`.
- Avoid circular imports by passing arrays and parameters, not module objects or callbacks.

## Experimental paths
Run clean baseline first. Then vary one factor at a time: equalization, noise type/level, denoising filter, detector threshold or LoG sigma. Keep source image and other parameters fixed for fair comparisons.

## Edge detection versus segmentation
Sobel/Prewitt estimate first-order intensity gradients; LoG smooths then uses the second derivative and zero crossings. Their outputs are boundary candidates. Semantic segmentation requires assigning pixels to meaningful regions/classes, which this project does not implement. A later classical segmentation extension could connect and fill contours or use region-based methods, but it is outside the approved scope.
