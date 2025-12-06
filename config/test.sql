-- 如果存储过程已存在，则先删除
DROP PROCEDURE IF EXISTS TEST;

-- 创建存储过程
create procedure TEST()
BEGIN
    select * from sys_user;
END