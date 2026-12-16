import qrcode

git_link = 'https://github.com/janhvimohadikar'
git = qrcode.QRCode(version = 5 , box_size = 9, border = 10)

git.add_data(git_link)
git.make()

gitqr = git.make_image(fill_color = 'crimson' , back_color = 'white')
gitqr.save('Github_qr.png')