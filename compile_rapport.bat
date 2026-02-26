@echo off
echo ================================================
echo Compilation du rapport LaTeX EDA
echo ================================================
echo.

echo Etape 1: Premiere compilation...
pdflatex -interaction=nonstopmode rapport_eda_compact.tex

echo.
echo Etape 2: Compilation table des matieres...
pdflatex -interaction=nonstopmode rapport_eda_compact.tex

echo.
echo Etape 3: Nettoyage fichiers temporaires...
del *.aux *.log *.out *.toc 2>nul

echo.
echo ================================================
echo TERMINE! Le fichier rapport_eda_compact.pdf est pret!
echo ================================================
pause
