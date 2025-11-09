● Bash(cd flask_image_app && flask db migrate -m "Initial migration with
Image model")
⎿ PreToolUse:Bash hook succeeded:
⎿ Error: Exit code 1
Traceback (most recent call last):
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\engine\base.py", line 143, in **init**
self.\_dbapi_connection = engine.raw_connection()
^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\engine\base.py", line 3301, in raw_connection
return self.pool.connect()
^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 447, in connect
return \_ConnectionFairy.\_checkout(self)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 1264, in \_checkout
fairy = \_ConnectionRecord.checkout(pool)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 711, in checkout
rec = pool.\_do_get()
^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\impl.py", line 177, in \_do_get
with util.safe_reraise():
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\util\langhelpers.py", line 224, in **exit**  
 raise exc_value.with_traceback(exc_tb)
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\impl.py", line 175, in \_do_get
return self.\_create_connection()
^^^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 388, in \_create_connection  
 return \_ConnectionRecord(self)
^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 673, in **init**
self.**connect()
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 899, in **connect
with util.safe_reraise():
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\util\langhelpers.py", line 224, in **exit**  
 raise exc_value.with_traceback(exc_tb)
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\pool\base.py", line 895, in \_\_connect
self.dbapi_connection = connection = pool.\_invoke_creator(self)  
 ^^^^^^^^^^^^^^^^^^^^^^^^^^  
 File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\engine\create.py", line 661, in connect
return dialect.connect(*cargs, \*\*cparams)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
te-packages\sqlalchemy\engine\default.py", line 629, in connect
return self.loaded_dbapi.connect(*cargs, \*\*cparams) # type:  
 ignore[no-any-return] # NOQA: E501
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.OperationalError: unable to open database file

     The above exception was the direct cause of the following exception:

     Traceback (most recent call last):
       File "<frozen runpy>", line 198, in _run_module_as_main
       File "<frozen runpy>", line 88, in _run_code
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Script
     s\flask.exe\__main__.py", line 6, in <module>
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\flask\cli.py", line 1064, in main
         cli.main()
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\click\core.py", line 1078, in main
         rv = self.invoke(ctx)
              ^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\click\core.py", line 1688, in invoke
         return _process_result(sub_ctx.command.invoke(sub_ctx))
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\click\core.py", line 1688, in invoke
         return _process_result(sub_ctx.command.invoke(sub_ctx))
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\click\core.py", line 1434, in invoke
         return ctx.invoke(self.callback, **ctx.params)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\click\core.py", line 783, in invoke
         return __callback(*args, **kwargs)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\click\decorators.py", line 33, in new_func
         return f(get_current_context

     ... [1293 characters truncated] ...

     ib\site-packages\alembic\script\base.py", line 545, in run_env
         util.load_python_file(self.dir, "env.py")
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\alembic\util\pyfiles.py", line 116, in load_python_file
         module = load_module_py(module_id, path)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\alembic\util\pyfiles.py", line 136, in load_module_py
         spec.loader.exec_module(module)  # type: ignore
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "<frozen importlib._bootstrap_external>", line 995, in exec_module
       File "<frozen importlib._bootstrap>", line 488, in
     _call_with_frames_removed
       File "D:\2-Project\pengolahan_citra\flask_image_app\migrations\env.py",
      line 113, in <module>
         run_migrations_online()
       File "D:\2-Project\pengolahan_citra\flask_image_app\migrations\env.py",
      line 99, in run_migrations_online
         with connectable.connect() as connection:
              ^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\base.py", line 3277, in connect
         return self._connection_cls(self)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\base.py", line 145, in __init__
         Connection._handle_dbapi_exception_noconnection(
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\base.py", line 2440, in
     _handle_dbapi_exception_noconnection
         raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\base.py", line 143, in __init__
         self._dbapi_connection = engine.raw_connection()
                                  ^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\base.py", line 3301, in raw_connection
         return self.pool.connect()
                ^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 447, in connect
         return _ConnectionFairy._checkout(self)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 1264, in _checkout
         fairy = _ConnectionRecord.checkout(pool)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 711, in checkout
         rec = pool._do_get()
               ^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\impl.py", line 177, in _do_get
         with util.safe_reraise():
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\util\langhelpers.py", line 224, in __exit__
         raise exc_value.with_traceback(exc_tb)
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\impl.py", line 175, in _do_get
         return self._create_connection()
                ^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 388, in _create_connection
         return _ConnectionRecord(self)
                ^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 673, in __init__
         self.__connect()
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 899, in __connect
         with util.safe_reraise():
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\util\langhelpers.py", line 224, in __exit__
         raise exc_value.with_traceback(exc_tb)
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\pool\base.py", line 895, in __connect
         self.dbapi_connection = connection = pool._invoke_creator(self)
                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\create.py", line 661, in connect
         return dialect.connect(*cargs, **cparams)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       File "C:\Users\MODERN 14\AppData\Local\Programs\Python\Python312\Lib\si
     te-packages\sqlalchemy\engine\default.py", line 629, in connect
         return self.loaded_dbapi.connect(*cargs, **cparams)  # type:
     ignore[no-any-return]  # NOQA: E501
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) unable to
     open database file
     (Background on this error at: https://sqlalche.me/e/20/e3q8)
