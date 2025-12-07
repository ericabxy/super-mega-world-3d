DEUTEX = deutex

normal:
	$(MAKE) -C bootstrap
	$(DEUTEX) -doom2 bootstrap -overwrite -make config/wadinfo.txt megabros.wad

clean:
	$(MAKE) -C bootstrap clean
	$(RM) megabros.wad
