-- 如果存储过程已存在，则先删除
DROP PROCEDURE IF EXISTS INIT_ITEM_TYPE;

-- 创建新的存储过程
CREATE PROCEDURE INIT_ITEM_TYPE()

BEGIN

    -- 初始化计数器
    SET @i = 1; -- 一级分类计数器

    -- 循环插入 2 个一级分类
    WHILE @i <= 2 DO

        -- 生成一级分类名称
        SET @type_name = CONCAT('TEST-一级-', LPAD(@i, 3, '0'));

        -- 插入一级分类
        INSERT INTO wms_item_type (
            parent_id,
            type_name,
            status,
            del_flag,
            create_time,
            update_time
        ) VALUES (
            0,                  -- parent_id: 一级分类
            @type_name,
            '0',                -- status: 正常
            '0',                -- del_flag: 未删除
            NOW(),              -- create_time
            NOW()               -- update_time
        );

        -- 获取刚插入的一级分类的 item_type_id
        SET @parent_id = LAST_INSERT_ID();

        -- 生成二级分类名称
        SET @sub_type_name = CONCAT('TEST-二级-', LPAD(@i, 3, '0'));

        -- 插入二级分类
        INSERT INTO wms_item_type (
            parent_id,
            type_name,
            status,
            del_flag,
            create_time,
            update_time
        ) VALUES (
            @parent_id,         -- parent_id: 一级分类 ID
            @sub_type_name,
            '0',                -- status: 正常
            '0',                -- del_flag: 未删除
            NOW(),              -- create_time
            NOW()               -- update_time
        );

        -- 一级分类计数器加 1
        SET @i = @i + 1;

    END WHILE;

END