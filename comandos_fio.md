# Comandos fio utilizados nos experimentos

## Ambiente experimental

- Processador: Intel Core i7-2600 @ 3.40 GHz
- Memória RAM: 16 GB DDR3
- SSD: Kingston SA400S37480G – 480 GB
- HD: Hitachi HUS724030ALE641 – 3 TB
- Sistema Operacional: Windows 11
- fio: 3.42

## Criação das pastas de teste

```powershell
mkdir C:\fio-test
mkdir D:\fio-test
mkdir C:\fio-resultados
```

## Script utilizado para executar os testes

O script executa 10 repetições para cada combinação de dispositivo, operação e tamanho de bloco.

```powershell
$testes = @(
    @{nome="ssd_read_4k";   arquivo="C:\fio-test\teste.dat"; rw="read";  bs="4k"},
    @{nome="ssd_read_64k";  arquivo="C:\fio-test\teste.dat"; rw="read";  bs="64k"},
    @{nome="ssd_read_1m";   arquivo="C:\fio-test\teste.dat"; rw="read";  bs="1m"},

    @{nome="ssd_write_4k";  arquivo="C:\fio-test\teste.dat"; rw="write"; bs="4k"},
    @{nome="ssd_write_64k"; arquivo="C:\fio-test\teste.dat"; rw="write"; bs="64k"},
    @{nome="ssd_write_1m";  arquivo="C:\fio-test\teste.dat"; rw="write"; bs="1m"},

    @{nome="hd_read_4k";    arquivo="D:\fio-test\teste.dat"; rw="read";  bs="4k"},
    @{nome="hd_read_64k";   arquivo="D:\fio-test\teste.dat"; rw="read";  bs="64k"},
    @{nome="hd_read_1m";    arquivo="D:\fio-test\teste.dat"; rw="read";  bs="1m"},

    @{nome="hd_write_4k";   arquivo="D:\fio-test\teste.dat"; rw="write"; bs="4k"},
    @{nome="hd_write_64k";  arquivo="D:\fio-test\teste.dat"; rw="write"; bs="64k"},
    @{nome="hd_write_1m";   arquivo="D:\fio-test\teste.dat"; rw="write"; bs="1m"}
)

for ($i = 1; $i -le 10; $i++) {
    foreach ($teste in $testes) {
        $saida = "C:\fio-resultados\$($teste.nome)_rep$i.json"

        fio `
            --name=$($teste.nome) `
            --filename=$($teste.arquivo) `
            --size=1G `
            --rw=$($teste.rw) `
            --bs=$($teste.bs) `
            --direct=1 `
            --output-format=json `
            --output=$saida
    }
}
```

## Configurações avaliadas

- Dispositivos: SSD e HD
- Operações: leitura sequencial e escrita sequencial
- Tamanhos de bloco: 4 KB, 64 KB e 1 MB
- Repetições: 10 por configuração
- Total: 120 execuções
- Tamanho do arquivo de teste: 1 GB
