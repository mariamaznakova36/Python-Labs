disk_size_mb = 1.44
bytes_per_symbol = 4
pages_per_book = 100
lines_per_page = 50
symbols_per_line = 25

disk_size_bytes = disk_size_mb * 1024 ** 2
book_size_bytes = (pages_per_book * lines_per_page *
                   symbols_per_line * bytes_per_symbol)
books_count = int(disk_size_bytes // book_size_bytes)

print("Количество книг, помещающихся на дискету:", books_count)
