# 大数据环境搭建（Hive 3.1.3 + Hadoop 3.3.6 兼容 JDK 8[推荐]/11)

### 1、软件准备

-  VMware WorkStations Pro
- ubuntu-24.04.3-live-server-amd64.iso
- SSH
- hadoop-3.3.6.tar.gz
- spark-3.5.9-bin-hadoop3.tgz
- apache-hive-3.1.3-bin.tar.gz
- tez-0.10.3.tar.gz[apache-tez-0.10.3-bin.tar.gz]

### 2、虚拟机搭建

1. 安装 VMware WorkStations Pro

2. 安装虚拟机 hwadee01

3. 启动配置（Hadoop 3+ 至少需要 4G 内存）

4. 启动虚拟机

5. 下载必要工具：net-tools lrzsz

6. 配置网络环境

   ```yaml
   # /etc/netplan/50-cloud-init.yaml
   network:
     version: 2
     renderer: networkd
     ethernets:
       ens33:  # 替换为你的网卡名称
         dhcp4: no
         addresses:
           - 192.168.65.252/24  # node1 的 IP，其他节点修改为对应 IP
         routes:
           - to: default
             via: 192.168.65.254   # 你的网关地址
         nameservers:
           addresses: [8.8.8.8, 114.114.114.114]
           
   sudo netplan try
   sudo netplan apply
   sudo netplan status
   ```

   

7. 置换 APT 数据源并更新

   ```sh
   # 备份
   sudo cp /etc/apt/sources.list.d/ubuntu.sources /etc/apt/sources.list.d/ubuntu.sources.bak
   
   sudo vim /etc/apt/sources.list.d/ubuntu.sources
   Types: deb
   URIs: https://mirrors.ustc.edu.cn/ubuntu/
   Suites: noble noble-updates noble-security
   Components: main restricted universe multiverse
   Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
    
   Types: deb
   URIs: https://mirrors.aliyun.com/ubuntu/
   Suites: noble noble-updates noble-security
   Components: main restricted universe multiverse
   Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
    
   Types: deb
   URIs: https://repo.huaweicloud.com/ubuntu/
   Suites: noble noble-updates noble-security
   Components: main restricted universe multiverse
   Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
    
   Types: deb
   URIS: https://mirrors.tuna.tsinghua.edu.cn/ubuntu/
   Suites: noble noble-updates noble-security
   Components: main restricted universe multiverse
   Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
   
   # 刷新软件源缓存
   sudo apt update
   # 可选：升级已安装软件
   sudo apt upgrade -y
   
   ```

   

8. 

   

### 3、Hadoop 环境搭建准备工作

1. 安装 JDK

   ```shell
   $ sudo apt install openjdk-8-jdk -y
   
   $ whereis java
   
   $ ll .. （一路查找软链，直到找到实际安装地址）
   
   
   # /usr/lib/jvm/java-8-openjdk-amd64
   # sudo sed -i -e 's/21.0.11/17.0.20/g' -e 's/4.0.0/3.1.3/g' -e 's/4.1.2/3.5.9/g' -e 's/3.5.0/3.3.6/g' -e 's/0.10.9.9/0.10.9.7/g' /etc/profile
   
   
   # sudo sed -i -e 's/jdk-17.0.20-oracle-x64/java-8-openjdk-amd64/g' 
   # sudo sed -i 's/java-8-openjdk-amd64/jdk-17.0.20-oracle-x64/g' 
   
   # 卸载
   sudo apt purge jdk-8
   ```

   

2. 配置 JAVA_HOME

   ```shell
   $ vi 或者 vim /etc/bashrc 或者 /etc/profile
   
   #在最后添加
   export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
   
   export PATH=$PATH:$JAVA_HOME/bin
   
   # 或者
   echo 'export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64' | sudo tee -a /etc/profile
   echo 'export PATH=$JAVA_HOME/bin:$PATH' | sudo tee -a /etc/profile
   source /etc/profile
   ```

   

3. 配置 SSH

   ```shell
   ssh-keygen -t rsa -P '' -f ~/.ssh/id_rsa
   cat ~/.ssh/id_rsa.pub >> ~/.ssh/authorized_keys
   chmod 0600 ~/.ssh/authorized_keys
   ```

### 4、Hadoop 环境搭建

- 配置 HADOOP_HOME

  ```shell
  $ vi 或者 vim /etc/bashrc 或者 /etc/profile
  
  #在最后添加
  # 配置 Hadoop
  export HADOOP_HOME=/home/hwadee/opt/hadoop-3.3.6
  export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
  export HADOOP_MAPRED_HOME=$HADOOP_HOME
  
  export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
  
  ```
  
  

#### 1、伪分布&完全分布模式

sudo sed -i -e 's/21.0.11/17.0.20/g' -e 's/4.0.0/3.1.3/g' -e 's/4.1.2/3.5.9/g' -e 's/3.5.0/3.3.6/g' -e 's/0.10.9.9/0.10.9.7/g' etc/hadoop/*.xml

sudo sed -i -e 's/21.0.11/17.0.20/g' -e 's/4.0.0/3.1.3/g' -e 's/4.1.2/3.5.9/g' -e 's/3.5.0/3.3.6/g' -e 's/0.10.9.9/0.10.9.7/g' etc/hadoop/*.sh

1. hadoop-env.sh

   ```shell
   export	JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
   export  HADOOP_HOME=/home/hwadee/opt/hadoop-3.3.6
   export  HADOOP_CONF_DIR=/home/hwadee/opt/hadoop-3.3.6/etc/hadoop
   
   export	HDFS_NAMENODE_USER=hwadee
   export	HDFS_DATANODE_USER=hwadee
   export	HDFS_SECONDARYNAMENODE_USER=hwadee
   
   export	YARN_RESOURCEMANAGER_USER=hwadee
   export	YARN_NODEMANAGER_USER=hwadee
   
   export	HADOOP_PID_DIR=/home/hwadee/lib/hadoop
   export	HADOOP_LOG_DIR=/home/hwadee/log/hadoop
   
   #HBase 集成配置
   #export HADOOP_CLASSPATH=$HADOOP_CLASSPATH:/opt/hbase-2.3.4/lib/*
   
   # 针对 JDK 17 的模块开放配置
   export HADOOP_OPTS="$HADOOP_OPTS -Djava.net.preferIPv4Stack=true"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.lang=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.lang.invoke=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.lang.reflect=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.io=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.net=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.nio=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.security=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.util=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/java.util.concurrent=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/sun.security.action=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/sun.security.x509=ALL-UNNAMED"
   export HADOOP_OPTS="$HADOOP_OPTS --add-opens=java.base/sun.nio.ch=ALL-UNNAMED"
   
   
   export HDFS_NAMENODE_OPTS="--add-opens java.base/java.lang=ALL-UNNAMED"
   export HDFS_DATANODE_OPTS="--add-opens java.base/java.lang=ALL-UNNAMED"
   ```

   

2. core-site.xml

   ```xml
   <configuration>
       <property>
          <name>hadoop.tmp.dir</name>
          <value>file:///home/hwadee/data/hadoop/hdfs/tmp</value>
       </property>
       <property>
           <name>fs.defaultFS</name>
           <value>hdfs://hwadee01</value>
       </property>
   </configuration>
   ```

   

3. hdfs-site.xml

   ```xml
   <configuration>
       <property>
           <name>dfs.replication</name>
           <!-- 伪分布式改为 1 -->
           <value>3</value>
       </property>
   
       <property>
           <name>dfs.namenode.name.dir</name>
           <value>file:///home/hwadee/data/hadoop/hdfs/name</value>
       </property>
   
       <property>
           <name>dfs.datanode.data.dir</name>
           <value>file:///home/hwadee/data/hadoop/hdfs/data</value>
       </property>
   
       <property>
           <name>dfs.namenode.secondary.http-address</name>
           <!-- 伪分布式改为 hwadee01 -->
           <value>hwadee02:9868</value>
       </property>
       
       <property>
           <name>dfs.namenode.checkpoint.dir</name>
           <value>file:///home/hwadee/data/hadoop/hdfs/namesecondary</value>
       </property>
   </configuration>
   ```

   

4. 创建文件夹

   ```shell
   mkdir -p /home/hwadee/data/hadoop/hdfs/tmp
   mkdir -p /home/hwadee/data/hadoop/hdfs/name
   mkdir -p /home/hwadee/data/hadoop/hdfs/data
   mkdir -p /home/hwadee/data/hadoop/hdfs/namesecondary
   mkdir -p /home/hwadee/data/hadoop/hdfs/nodemanager
   mkdir -p /home/hwadee/lib/hadoop
   mkdir -p /home/hwadee/log/hadoop
   ```

   

   

5. mapred-site.xml

   ```xml
   <configuration>
       <property>
           <name>yarn.app.mapreduce.am.env</name>
           <value>HADOOP_MAPRED_HOME=/home/hwadee/opt/hadoop-3.3.6</value>
       </property>
       <property>
           <name>mapreduce.map.env</name>
           <value>HADOOP_MAPRED_HOME=/home/hwadee/opt/hadoop-3.3.6</value>
       </property>
       <property>
           <name>mapreduce.reduce.env</name>
           <value>HADOOP_MAPRED_HOME=/home/hwadee/opt/hadoop-3.3.6</value>
       </property>
       
       <property>
           <name>mapreduce.framework.name</name>
           <value>yarn</value>
       </property>  
       
       <property>
           <name>mapreduce.application.classpath</name>
           <value>$HADOOP_MAPRED_HOME/share/hadoop/mapreduce/*:$HADOOP_MAPRED_HOME/share/hadoop/mapreduce/lib/*</value>
       </property>
   </configuration>
   ```

   

6. yarn-site.xml

   ```xml
   <configuration>
       <!-- ResourceManager 核心地址 -->
       <property>
           <name>yarn.resourcemanager.hostname</name>
           <value>hwadee01</value>
       </property>
   
       <!-- RM 的 RPC 地址（NodeManager 会用这个） -->
       <property>
           <name>yarn.resourcemanager.address</name>
           <value>hwadee01:8032</value>
       </property>
   
       <!-- RM 的调度器地址 -->
       <property>
           <name>yarn.resourcemanager.scheduler.address</name>
           <value>hwadee01:8030</value>
       </property>
   
       <!-- RM 的资源追踪地址 -->
       <property>
           <name>yarn.resourcemanager.resource-tracker.address</name>
           <value>hwadee01:8031</value>
       </property>
   
       <!-- RM 的管理员接口 -->
       <property>
           <name>yarn.resourcemanager.admin.address</name>
           <value>hwadee01:8033</value>
       </property>
   
       <!-- RM Web UI 地址 -->
       <property>
           <name>yarn.resourcemanager.webapp.address</name>
           <value>hwadee01:8088</value>
       </property>
   
       <!-- NodeManager 辅助服务 -->
       <property>
           <name>yarn.nodemanager.aux-services</name>
           <value>mapreduce_shuffle</value>
       </property>
   
       <!-- 白名单环境变量 -->
       <property>
           <name>yarn.nodemanager.env-whitelist</name>
           <value>JAVA_HOME,HADOOP_COMMON_HOME,HADOOP_HDFS_HOME,HADOOP_CONF_DIR,CLASSPATH_PREPEND_DISTCACHE,HADOOP_YARN_HOME,HADOOP_MAPRED_HOME</value>
       </property>
   
       <property>
           <name>yarn.scheduler.minimum-allocation-mb</name>
           <value>2048</value>
       </property>
   
       <property>
           <name>yarn.nodemanager.local-dirs</name>
           <value>/home/hwadee/data/hadoop/hdfs/nodemanager</value>
       </property>
   
       <property>
           <name>yarn.nodemanager.log-dirs</name>
           <value>/home/hwadee/log/hadoop</value>
       </property>
   </configuration>
   ```

   

7. mapred-env.sh

   ```sh
   export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
   
   # 或者
   echo 'export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64' | sudo tee -a mapred-env.sh
   ```

   

8. yarn-env.sh

   ```sh
   export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
   export YARN_RESOURCEMANAGER_OPTS="--add-opens java.base/java.lang=ALL-UNNAMED --add-opens java.base/java.lang.reflect=ALL-UNNAMED --add-opens java.base/java.security=ALL-UNNAMED"
   export YARN_NODEMANAGER_OPTS="--add-opens java.base/java.lang=ALL-UNNAMED --add-opens java.base/java.lang.reflect=ALL-UNNAMED --add-opens java.base/java.security=ALL-UNNAMED"
   
   # 或者
   echo 'export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64' | sudo tee -a yarn-env.sh
   ```

   

9. <span style='color:red;'>workers</span>

   ```sh
   # 伪分布式仅留存 hwadee01 即可
   hwadee01
   hwadee02
   hwadee03
   ```

10. /etc/hosts

    ```sh
    192.168.65.252	hwadee01
    # echo '192.168.65.252	hwadee01' | sudo tee -a /etc/hosts
    192.168.65.111	hwadee02
    192.168.65.112	hwadee03
    
    ```

    

11. 免密配置

    ```sh
    #编辑免密列表
    $ vim node-list.txt
    hwadee01
    hwadee02
    hwadee03
    192.168.65.252
    192.168.65.111
    192.168.65.112
    
    #将RSA公钥指纹加入到known_hosts文件中
    $ ssh-keyscan -t rsa -f node-list.txt > ~/.ssh/known_hosts
    
    ```

    

12. 将 /etc/hosts 和 ~/.ssh 复制到子节点上

    ```shell
    $ scp /etc/hosts hwadee@hwadee02:/etc/
    $ scp /etc/hosts hwadee@hwadee03:/etc/
    
    $ scp -r .ssh hwadee@hwadee02:~
    $ scp -r .ssh hwadee@hwadee03:~
    
    $ ssh hwadee02
    $ exit
    
    ```

    

13. 格式化 HDFS（主节点即可）

    ```sh
    $ bin/hdfs namenode -format
    ```

    

14. 启动 Hadoop 集群

    ```sh
    #单独启动 HDFS 和 YARN
    $ sbin/start-dfs.sh
    $ sbin/start-yarn.sh
    
    #或全部启动
    $ sbin/start-all.sh
    ```

    

15. 测试集群环境（参考伪分布模式测试效果）

    ```sh
    # 测试 HDFS
    $ bin/hadoop fs -mkdir /user
    $ bin/hdfs dfs -mkdir /user
    $ bin/hdfs dfs -mkdir /user/root
    $ bin/hdfs dfs -mkdir /input
    $ bin/hdfs dfs -put etc/hadoop/*.xml /input
    $ bin/hadoop jar share/hadoop/mapreduce/hadoop-mapreduce-examples-3.2.2.jar grep /input /output 'dfs[a-z.]+'
    $ bin/hdfs dfs -cat /output/*
    
    #复制到本地查看
    $ bin/hdfs dfs -get /output output
    $ cat output/*
    
    $ bin/hdfs dfs -mkdir /input
    $ bin/hdfs dfs -put etc/hadoop/*.xml /input
    $ bin/hadoop jar share/hadoop/mapreduce/hadoop-mapreduce-examples-3.2.2.jar grep /input /output01 'dfs[a-z.]+'
    $ bin/hdfs dfs -cat /output01/*
    
    $ bin/hadoop jar share/hadoop/mapreduce/hadoop-mapreduce-examples-3.2.2.jar wordcount /input/core-site.xml /output02
    
    $ bin/hdfs dfs -ls /output02
    $ bin/hdfs dfs -cat /output02/*
    ```

    

16. 关闭 YARN

    ```sh
    $ sbin/stop-dfs.sh
    $ sbin/stop-yarn.sh
    
    #或者
    $ sbin/stop-all.sh
    ```



### 5、Spark

#### 1 完全分布模式

1. 下载压缩包：本次采用 spark-3.5.9-bin-without-hadoop.tgz

2. 解压文件

   ```shell
   $ tar -zxvf spark-3.5.9-bin-without-hadoop.tgz
   $ mv spark-3.5.9-bin-without-hadoop.tgz spark-3.5.9
   
   ```

   

3. 配置系统环境

   ```sh
   export SPARK_HOME=/home/hwadee/opt/spark-3.5.9
   export PYTHONPATH=$SPARK_HOME/python:$SPARK_HOME/python/lib/py4j-0.10.9.7-src.zip
   export PYSPARK_PYTHON=python3
   
   export PATH=$PATH:$SPARK_HOME/bin
   
   
   alias vi=vim
   
   ```

   

4. spark-env.sh

   ```shell
   $ cp conf/spark-env.sh.template conf/spark-env.sh
   $ vim conf/spark-env.sh
   export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
   export HADOOP_HOME=/home/hwadee/opt/hadoop-3.3.6
   export HADOOP_CONF_DIR=/home/hwadee/opt/hadoop-3.3.6/etc/hadoop
   
   export SPARK_MASTER_HOST=hwadee01
   #export SPARK_MASTER_PORT=7077
   #export SPARK_MASTER_WEBUI_PORT=8080
   #export SPARK_WORKER_CORES=1
   #export SPARK_WORKER_MEMORY=1024M
   
   export SPARK_PID_DIR=/home/hwadee/lib/spark
   export SPARK_LOG_DIR=/home/hwadee/log/spark
   export LD_LIBRARY_PATH=$HADOOP_HOME/lib/native/:$LD_LIBRARY_PATH
   export SPARK_DIST_CLASSPATH=$(${HADOOP_HOME}/bin/hadoop classpath)
   
   ```
   
   
   
5. workers

   ```shell
   $ vim conf/workers
   # 伪分布式只需要保留 hwadee01
   hwadee01
   hwadee02
   hwadee03
   
   ```

   

6. 推送 /etc/bashrc 和 spark-3.5.9

   ```shell
   $ scp /etc/profile root@hwadee02:/etc/
   $ scp /etc/profile root@hwadee03:/etc/
   $ scp -r /opt/spark-3.5.9 root@hwadee02:/opt/
   $ scp -r /opt/spark-3.5.9 root@hwadee03:/opt/
   
   ```

   

7. 同步创建 PID 和 日志文件

   ```shell
   $ mkdir -p /home/hwadee/lib/spark /home/hwadee/log/spark
   $ ssh hwadee02 "mkdir -p /home/hwadee/lib/spark /home/hwadee/log/spark"
   $ ssh hwadee03 "mkdir -p /home/hwadee/lib/spark /home/hwadee/log/spark"
   
   ```
   
   
   
8. 启动 Spark

   ```shell
   #优先启动 Hadoop 集群
   $ sbin/start-all.sh
   $ jps
   # Master
   # Worker
   
   ```

   

9. 测试验证

   ```shell
   $ vim 123.txt
   #aaaa
   #bbb
   #dd
   #ddd
   #cc
   #sss   sss
   
   $ vim 456.txt
   #1111
   #2222
   #3333
   #4444
   #5555
   
   $ hdfs dfs -put 123.txt /input
   $ hdfs dfs -put 456.txt /input
   
   $ bin/spark-shell
   Setting default log level to "WARN".
   To adjust logging level use sc.setLogLevel(newLevel). For SparkR, use setLogLevel(newLevel).
   Spark context Web UI available at http://hwadee03:4040
   Spark context available as 'sc' (master = local[*], app id = local-1616075286378).
   Spark session available as 'spark'.
   Welcome to
         ____              __
        / __/__  ___ _____/ /__
       _\ \/ _ \/ _ `/ __/  '_/
      /___/ .__/\_,_/_/ /_/\_\   version 2.4.7
         /_/
            
   Using Scala version 2.11.12 (Java HotSpot(TM) 64-Bit Server VM, Java 1.8.0_261)
   Type in expressions to have them evaluated.
   Type :help for more information.
   
   scala> val f1 = sc.textFile("hdfs://hwadee03/input/123.txt")
   f1: org.apache.spark.rdd.RDD[String] = hdfs://hwadee03/input/123.txt MapPartitionsRDD[1] at textFile at <console>:24
   
   scala> val f2 = spark.read.textFile("/input/456.txt")
   f2: org.apache.spark.sql.Dataset[String] = [value: string]
   
   scala> f1.count()
   res0: Long = 7                                                                  
   
   scala> f2.count()
   res1: Long = 5                                                                  
   
   scala> f1.first()
   res2: String = aaaa
   
   scala> f2.first()
   res3: String = 1111
   
   ```

   

10. 提交任务到 Spark

    ```shell
    $ spark-3.5.9/bin/spark-submit --master spark://hwadee03:7077 --class org.apache.spark.examples.SparkPi spark-3.5.9/examples/jars/spark-examples_2.11-2.4.7.jar
    2021-03-18 21:30:43,169 INFO spark.SparkContext: Running Spark version 2.4.7
    2021-03-18 21:30:43,236 INFO spark.SparkContext: Submitted application: Spark Pi
    2021-03-18 21:30:43,402 INFO spark.SecurityManager: Changing view acls to: root
    2021-03-18 21:30:43,402 INFO spark.SecurityManager: Changing modify acls to: root
    2021-03-18 21:30:43,402 INFO spark.SecurityManager: Changing view acls groups to: 
    2021-03-18 21:30:43,402 INFO spark.SecurityManager: Changing modify acls groups to: 
    2021-03-18 21:30:43,403 INFO spark.SecurityManager: SecurityManager: authentication disabled; ui acls disabled; users  with view permissions: Set(root); groups with view permissions: Set(); users  with modify permissions: Set(root); groups with modify permissions: Set()
    2021-03-18 21:30:44,016 INFO util.Utils: Successfully started service 'sparkDriver' on port 44564.
    2021-03-18 21:30:44,108 INFO spark.SparkEnv: Registering MapOutputTracker
    2021-03-18 21:30:44,164 INFO spark.SparkEnv: Registering BlockManagerMaster
    2021-03-18 21:30:44,167 INFO storage.BlockManagerMasterEndpoint: Using org.apache.spark.storage.DefaultTopologyMapper for getting topology information
    2021-03-18 21:30:44,168 INFO storage.BlockManagerMasterEndpoint: BlockManagerMasterEndpoint up
    2021-03-18 21:30:44,181 INFO storage.DiskBlockManager: Created local directory at /tmp/blockmgr-f176ecd4-1bb6-4250-8d45-5d1e0930c15d
    2021-03-18 21:30:44,208 INFO memory.MemoryStore: MemoryStore started with capacity 413.9 MB
    2021-03-18 21:30:44,222 INFO spark.SparkEnv: Registering OutputCommitCoordinator
    2021-03-18 21:30:44,356 INFO util.log: Logging initialized @5225ms
    2021-03-18 21:30:44,469 INFO server.Server: jetty-9.3.z-SNAPSHOT, build timestamp: 2019-08-14T05:28:18+08:00, git hash: 84700530e645e812b336747464d6fbbf370c9a20
    2021-03-18 21:30:44,498 INFO server.Server: Started @5369ms
    2021-03-18 21:30:44,516 INFO server.AbstractConnector: Started ServerConnector@9fecdf1{HTTP/1.1,[http/1.1]}{0.0.0.0:4040}
    2021-03-18 21:30:44,516 INFO util.Utils: Successfully started service 'SparkUI' on port 4040.
    2021-03-18 21:30:44,581 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@17f460bb{/jobs,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,583 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@53bf7094{/jobs/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,584 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@26f1249d{/jobs/job,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,599 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@28b576a9{/jobs/job/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,600 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@7cf7aee{/stages,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,600 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@2f6bbeb0{/stages/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,601 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@1b1637e1{/stages/stage,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,602 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@169da7f2{/stages/stage/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,603 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@3c1e23ff{/stages/pool,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,620 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@ceb4bd2{/stages/pool/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,621 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@60297f36{/storage,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,622 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@1bf0f6f6{/storage/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,623 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@56bc3fac{/storage/rdd,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,624 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@df4b72{/storage/rdd/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,625 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@2ba45490{/environment,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,627 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@37ff4054{/environment/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,628 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@894858{/executors,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,629 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@7af707e0{/executors/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,646 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@737edcfa{/executors/threadDump,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,647 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@3ecedf21{/executors/threadDump/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,676 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@74cf8b28{/static,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,678 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@cda4919{/,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,680 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@7f4d9395{/api,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,681 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@79c5636f{/jobs/job/kill,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,682 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@1929425f{/stages/stage/kill,null,AVAILABLE,@Spark}
    2021-03-18 21:30:44,686 INFO ui.SparkUI: Bound SparkUI to 0.0.0.0, and started at http://hwadee03:4040
    2021-03-18 21:30:44,736 INFO spark.SparkContext: Added JAR file:/opt/spark-3.5.9/examples/jars/spark-examples_2.11-2.4.7.jar at spark://hwadee03:44564/jars/spark-examples_2.11-2.4.7.jar with timestamp 1616074244736
    2021-03-18 21:30:44,999 INFO client.StandaloneAppClient$ClientEndpoint: Connecting to master spark://hwadee03:7077...
    2021-03-18 21:30:45,174 INFO client.TransportClientFactory: Successfully created connection to hwadee03/192.168.108.139:7077 after 102 ms (0 ms spent in bootstraps)
    2021-03-18 21:30:45,473 INFO cluster.StandaloneSchedulerBackend: Connected to Spark cluster with app ID app-20210318213045-0000
    2021-03-18 21:30:45,519 INFO util.Utils: Successfully started service 'org.apache.spark.network.netty.NettyBlockTransferService' on port 33314.
    2021-03-18 21:30:45,521 INFO netty.NettyBlockTransferService: Server created on hwadee03:33314
    2021-03-18 21:30:45,524 INFO storage.BlockManager: Using org.apache.spark.storage.RandomBlockReplicationPolicy for block replication policy
    2021-03-18 21:30:45,585 INFO client.StandaloneAppClient$ClientEndpoint: Executor added: app-20210318213045-0000/0 on worker-20210318211858-192.168.108.141-34593 (192.168.108.141:34593) with 1 core(s)
    2021-03-18 21:30:45,589 INFO cluster.StandaloneSchedulerBackend: Granted executor ID app-20210318213045-0000/0 on hostPort 192.168.108.141:34593 with 1 core(s), 1024.0 MB RAM
    2021-03-18 21:30:45,602 INFO client.StandaloneAppClient$ClientEndpoint: Executor added: app-20210318213045-0000/1 on worker-20210318211903-192.168.108.139-40330 (192.168.108.139:40330) with 1 core(s)
    2021-03-18 21:30:45,603 INFO cluster.StandaloneSchedulerBackend: Granted executor ID app-20210318213045-0000/1 on hostPort 192.168.108.139:40330 with 1 core(s), 1024.0 MB RAM
    2021-03-18 21:30:45,603 INFO client.StandaloneAppClient$ClientEndpoint: Executor added: app-20210318213045-0000/2 on worker-20210318211859-192.168.108.140-41728 (192.168.108.140:41728) with 1 core(s)
    2021-03-18 21:30:45,605 INFO cluster.StandaloneSchedulerBackend: Granted executor ID app-20210318213045-0000/2 on hostPort 192.168.108.140:41728 with 1 core(s), 1024.0 MB RAM
    2021-03-18 21:30:45,791 INFO storage.BlockManagerMaster: Registering BlockManager BlockManagerId(driver, hwadee03, 33314, None)
    2021-03-18 21:30:45,800 INFO storage.BlockManagerMasterEndpoint: Registering block manager hwadee03:33314 with 413.9 MB RAM, BlockManagerId(driver, hwadee03, 33314, None)
    2021-03-18 21:30:45,862 INFO storage.BlockManagerMaster: Registered BlockManager BlockManagerId(driver, hwadee03, 33314, None)
    2021-03-18 21:30:45,863 INFO storage.BlockManager: Initialized BlockManager: BlockManagerId(driver, hwadee03, 33314, None)
    2021-03-18 21:30:46,027 INFO client.StandaloneAppClient$ClientEndpoint: Executor updated: app-20210318213045-0000/0 is now RUNNING
    2021-03-18 21:30:46,028 INFO client.StandaloneAppClient$ClientEndpoint: Executor updated: app-20210318213045-0000/2 is now RUNNING
    2021-03-18 21:30:46,156 INFO client.StandaloneAppClient$ClientEndpoint: Executor updated: app-20210318213045-0000/1 is now RUNNING
    2021-03-18 21:30:46,729 INFO handler.ContextHandler: Started o.s.j.s.ServletContextHandler@2227a6c1{/metrics/json,null,AVAILABLE,@Spark}
    2021-03-18 21:30:46,882 INFO cluster.StandaloneSchedulerBackend: SchedulerBackend is ready for scheduling beginning after reached minRegisteredResourcesRatio: 0.0
    2021-03-18 21:30:49,102 INFO spark.SparkContext: Starting job: reduce at SparkPi.scala:38
    2021-03-18 21:30:49,279 INFO scheduler.DAGScheduler: Got job 0 (reduce at SparkPi.scala:38) with 2 output partitions
    2021-03-18 21:30:49,280 INFO scheduler.DAGScheduler: Final stage: ResultStage 0 (reduce at SparkPi.scala:38)
    2021-03-18 21:30:49,281 INFO scheduler.DAGScheduler: Parents of final stage: List()
    2021-03-18 21:30:49,284 INFO scheduler.DAGScheduler: Missing parents: List()
    2021-03-18 21:30:49,323 INFO scheduler.DAGScheduler: Submitting ResultStage 0 (MapPartitionsRDD[1] at map at SparkPi.scala:34), which has no missing parents
    2021-03-18 21:30:50,536 INFO memory.MemoryStore: Block broadcast_0 stored as values in memory (estimated size 2.0 KB, free 413.9 MB)
    2021-03-18 21:30:50,780 INFO memory.MemoryStore: Block broadcast_0_piece0 stored as bytes in memory (estimated size 1381.0 B, free 413.9 MB)
    2021-03-18 21:30:50,785 INFO storage.BlockManagerInfo: Added broadcast_0_piece0 in memory on hwadee03:33314 (size: 1381.0 B, free: 413.9 MB)
    2021-03-18 21:30:50,826 INFO spark.SparkContext: Created broadcast 0 from broadcast at DAGScheduler.scala:1184
    2021-03-18 21:30:50,965 INFO scheduler.DAGScheduler: Submitting 2 missing tasks from ResultStage 0 (MapPartitionsRDD[1] at map at SparkPi.scala:34) (first 15 tasks are for partitions Vector(0, 1))
    2021-03-18 21:30:50,967 INFO scheduler.TaskSchedulerImpl: Adding task set 0.0 with 2 tasks
    2021-03-18 21:30:53,939 INFO cluster.CoarseGrainedSchedulerBackend$DriverEndpoint: Registered executor NettyRpcEndpointRef(spark-client://Executor) (192.168.108.141:39636) with ID 0
    2021-03-18 21:30:54,096 INFO scheduler.TaskSetManager: Starting task 0.0 in stage 0.0 (TID 0, 192.168.108.141, executor 0, partition 0, PROCESS_LOCAL, 7870 bytes)
    2021-03-18 21:30:54,210 INFO cluster.CoarseGrainedSchedulerBackend$DriverEndpoint: Registered executor NettyRpcEndpointRef(spark-client://Executor) (192.168.108.140:56676) with ID 2
    2021-03-18 21:30:54,213 INFO scheduler.TaskSetManager: Starting task 1.0 in stage 0.0 (TID 1, 192.168.108.140, executor 2, partition 1, PROCESS_LOCAL, 7870 bytes)
    2021-03-18 21:30:54,480 INFO storage.BlockManagerMasterEndpoint: Registering block manager 192.168.108.141:38810 with 413.9 MB RAM, BlockManagerId(0, 192.168.108.141, 38810, None)
    2021-03-18 21:30:54,726 INFO storage.BlockManagerMasterEndpoint: Registering block manager 192.168.108.140:37853 with 413.9 MB RAM, BlockManagerId(2, 192.168.108.140, 37853, None)
    2021-03-18 21:30:56,329 INFO storage.BlockManagerInfo: Added broadcast_0_piece0 in memory on 192.168.108.141:38810 (size: 1381.0 B, free: 413.9 MB)
    2021-03-18 21:30:56,335 INFO storage.BlockManagerInfo: Added broadcast_0_piece0 in memory on 192.168.108.140:37853 (size: 1381.0 B, free: 413.9 MB)
    2021-03-18 21:30:57,543 INFO scheduler.TaskSetManager: Finished task 1.0 in stage 0.0 (TID 1) in 3305 ms on 192.168.108.140 (executor 2) (1/2)
    2021-03-18 21:30:57,605 INFO scheduler.TaskSetManager: Finished task 0.0 in stage 0.0 (TID 0) in 3618 ms on 192.168.108.141 (executor 0) (2/2)
    2021-03-18 21:30:57,643 INFO scheduler.TaskSchedulerImpl: Removed TaskSet 0.0, whose tasks have all completed, from pool 
    2021-03-18 21:30:57,647 INFO scheduler.DAGScheduler: ResultStage 0 (reduce at SparkPi.scala:38) finished in 8.120 s
    2021-03-18 21:30:57,670 INFO scheduler.DAGScheduler: Job 0 finished: reduce at SparkPi.scala:38, took 8.567554 s
    'Pi is roughly 3.1412557062785313'
    2021-03-18 21:30:57,718 INFO server.AbstractConnector: Stopped Spark@9fecdf1{HTTP/1.1,[http/1.1]}{0.0.0.0:4040}
    2021-03-18 21:30:57,757 INFO ui.SparkUI: Stopped Spark web UI at http://hwadee03:4040
    2021-03-18 21:30:57,763 INFO cluster.StandaloneSchedulerBackend: Shutting down all executors
    2021-03-18 21:30:57,764 INFO cluster.CoarseGrainedSchedulerBackend$DriverEndpoint: Asking each executor to shut down
    2021-03-18 21:30:57,813 INFO spark.MapOutputTrackerMasterEndpoint: MapOutputTrackerMasterEndpoint stopped!
    2021-03-18 21:30:57,947 WARN nio.NioEventLoop: Selector.select() returned prematurely 512 times in a row; rebuilding Selector io.netty.channel.nio.SelectedSelectionKeySetSelector@2927d538.
    2021-03-18 21:30:57,948 INFO nio.NioEventLoop: Migrated 1 channel(s) to the new Selector.
    2021-03-18 21:30:57,968 INFO memory.MemoryStore: MemoryStore cleared
    2021-03-18 21:30:57,969 INFO storage.BlockManager: BlockManager stopped
    2021-03-18 21:30:57,981 INFO storage.BlockManagerMaster: BlockManagerMaster stopped
    2021-03-18 21:30:57,991 INFO scheduler.OutputCommitCoordinator$OutputCommitCoordinatorEndpoint: OutputCommitCoordinator stopped!
    2021-03-18 21:30:58,045 INFO spark.SparkContext: Successfully stopped SparkContext
    2021-03-18 21:30:58,090 INFO util.ShutdownHookManager: Shutdown hook called
    2021-03-18 21:30:58,102 INFO util.ShutdownHookManager: Deleting directory /tmp/spark-453f6a72-c547-4ce0-a8af-1d2a46d23baa
    2021-03-18 21:30:58,125 INFO util.ShutdownHookManager: Deleting directory /tmp/spark-d06e24bd-6c08-4e08-a85a-841551b9f829
    
    ```

    

#### 2 集成 Hive

- spark-env.sh

  ```shell
  $ vim conf/spark-env.sh
  export SPARK_CLASSPATH=$SPARK_CLASSPATH:/opt/hive-2.3.8/lib/mysql-connector-java-5.1.49.jar
  
  ```

  

#### 3、FAQ

1. PyCharm 报错找不到系统文件：运行时未找到 Spark 相关库文件，配置 Environment：PYTHONUNBUFFERED=1;SPARK_HOME=C:\Software\spark-3.0.3-bin-hadoop3.2;PYSAPRK_PYTHON=python;HADOOP_USER_NAME=root(针对 HDFS 3.x 用户权限)
2. pyspark 如果是 2.4.x 版本以及 python 环境是 3.8 时，会报 TypeError: an integer is required (got type bytes) 错误



#### 4、Windows 基础运行环境配置

1、JDK 环境配置 -> 建议 JDK 21 -> JAVA_HOME -> path添加 %JAVA_HOME%/bin

2、Hadoop环境配置->默认配置，但是需要支持Windows环境 -> HADOOP_HOME;HADOOP_USER_NAME=hwadee-> path 添加 %HADOOP_HOME%/bin

3、Python环境配置（可以延后配置，对应的 Python环境变量也延后配置）-> PYTHON_HOME -> path 添加 %PYTHON_HOME%；%PYTHON_HOME%/Scripts

4、Spark环境配置 -> SPARK_HOME;PYSPARK_PYTHON=python -> path 添加 %SPARK_HOME%/bin



### 6、Hive

官网镜像下载【最新版本】：https://downloads.apache.org/hive/

历史镜像下载：https://mirrors.huaweicloud.com/apache/hive/

#### 1、配置环境

```sh
# /etc/profile
export HIVE_HOME=/home/hwadee/opt/hive-3.1.3

export PATH=$PATH:$HIVE_HOME/bin
```



#### 2、安装 MySQL 【存放元数据】

```sh
sudo apt update
sudo apt install mysql-server -y
# 也可以指定版本如
# sudo apt install mysql-server-8.0.36

# 查看mysql服务状态
sudo systemctl status mysql
 
# 启动或关闭mysql服务,默认开机自启，可以不执行
# sudo systemctl start mysql
# sudo systemctl stop mysql
# sudo systemctl restart mysql
 
 
# 首次进入 MySQL，无密码，直接回车
sudo mysql -u root -p

# 设置ubuntu24的mysql8允许远程登录
mysql> use mysql;
mysql> select host, user, plugin from user;
mysql> update user set host = '%' where user = 'root';
mysql> flush privileges; 
mysql> ALTER USER 'root'@'%' IDENTIFIED WITH mysql_native_password BY 'root'; 
mysql> flush privileges;


# 修改mysql配置文件，
sudo vim /etc/mysql/mysql.conf.d/mysqld.cnf
# 进入后注释掉 bind-address = 127.0.0.1 这一行
 
# 重启mysql
sudo systemctl restart mysql
```



#### 3、配置 Hive

1. hive-env.sh

   ```sh
   $ cp hive-env.sh.template hive-env.sh & vim hive-env.sh
   export HADOOP_HOME=/home/hwadee/opt/hadoop-3.3.6
   
   export HIVE_CONF_DIR=/home/hwadee/opt/hive-3.1.3/conf
   ```

   

2. hive-site.xml

   ```xml
   $ vim hive-site.xml
   <?xml version="1.0" encoding="UTF-8" standalone="no"?>
   <?xml-stylesheet type="text/xsl" href="configuration.xsl"?>
   <configuration>
       <!-- MySQL 存储 Hive 元数据 -->
       <property>
         <name>javax.jdo.option.ConnectionURL</name>
         <value>jdbc:mysql://hwadee01:3306/metastore?createDatabaseIfNotExist=true&amp;useSSL=false&amp;allowPublicKeyRetrieval=true</value>
       </property>
       <property>
         <name>javax.jdo.option.ConnectionDriverName</name>
         <value>com.mysql.cj.jdbc.Driver</value>
       </property>
       <property>
         <name>javax.jdo.option.ConnectionUserName</name>
         <value>root</value>
       </property>
       <property>
         <name>javax.jdo.option.ConnectionPassword</name>
         <value>root</value>
       </property>
    
       <!-- Hive表数据存储在HDFS路径 -->
       <property>
         <name>hive.metastore.warehouse.dir</name>
         <value>/user/hive/warehouse</value>
       </property>
       
       <!-- 指定HiveServer2 所在host -->
       <property>
         <name>hive.server2.thrift.bind.host</name>
         <value>hwadee01</value>
       </property>
    
       <!-- 指定HiveServer2 端口 -->
       <property>
         <name>hive.server2.thrift.port</name>
         <value>10000</value>
       </property>
    
       <!-- Hive MetaStore服务 --> 
       <property>
         <name>hive.metastore.uris</name>
         <value>thrift://hwadee01:9083</value>
       </property>
   
       <property>
           <name>hive.metastore.event.db.notification.api.auth</name>
           <value>false</value>
       </property>
       
       <property>
           <name>hive.cli.print.header</name>
           <value>true</value>
       </property>
   
       <property>
           <name>hive.cli.print.current.db</name>
           <value>true</value>
       </property>
       
       <!-- 允许匿名用户连接（开发环境） -->
       <property>
           <name>hive.server2.authentication</name>
           <value>NONE</value>
       </property>
   
       <!-- 修改临时目录为绝对路径 -->
       <property>
           <name>hive.exec.local.scratchdir</name>
           <value>/home/hwadee/tmp/hive/${user.name}</value>
       </property>
   
       <property>
           <name>hive.downloaded.resources.dir</name>
           <value>/home/hwadee/tmp/hive/${user.name}_resources</value>
       </property>
   
       <property>
           <name>hive.scratch.dir.permission</name>
           <value>733</value>
       </property>
   
       <!-- 关键：修改这个配置，不要使用 ${system:...} 占位符 -->
       <property>
           <name>hive.exec.scratchdir</name>
           <value>/home/hwadee/tmp/hive</value>
       </property>
   
       <!-- 禁用 doAs，使用启动用户执行 -->
       <property>
           <name>hive.server2.enable.doAs</name>
           <value>false</value>
       </property>
       
       <!-- 确保使用 hwadee 作为默认用户 -->
       <property>
           <name>hive.metastore.execute.setugi</name>
           <value>false</value>
       </property>
       
       <!-- 禁用 ACID 事务 -->
       <property>
           <name>hive.support.concurrency</name>
           <value>false</value>
       </property>
       
       <property>
           <name>hive.txn.manager</name>
           <value>org.apache.hadoop.hive.ql.lockmgr.DummyTxnManager</value>
       </property>
       
       <property>
           <name>hive.strict.checks.cartesian.product</name>
           <value>false</value>
       </property>
       
       <!-- 禁用向量化执行 -->
       <property>
           <name>hive.vectorized.execution.enabled</name>
           <value>false</value>
       </property>
       
       <!-- 选择 Hadoop MapReduce 作为任务执行引擎
       <property>
           <name>hive.execution.engine</name>
           <value>mr</value>
       </property>
   	-->
   
   </configuration>
   ```
   
   

#### 4、初始化 Hive 元数据库

```sh
bin/schematool -initSchema -dbType mysql -verbose

# 修改元数据库字符集
# Hive元数据库的字符集默认为Latin1，由于其不支持中文字符，所以建表语句中如果包含中文注释，会出现乱码现象。如需解决乱码问题，修改Hive元数据库中存储注释的字段的字符集为utf-8。
# 字段注释
mysql> use metastore;
mysql> alter table COLUMNS_V2 modify column COMMENT varchar(4000) character set utf8;
# 表注释
mysql> alter table TABLE_PARAMS modify column PARAM_VALUE mediumtext character set utf8;
```



#### 5、在 Hadoop 上集成 【Hive On Hadoop】

1. 配置环境

   ```sh
   # /etc/profile
   # export HADOOP_OPTS="-Djava.security.egd=file:/dev/urandom -Dlog4j2.formatMsgNoLookups=true"
   # export HADOOP_CLASSPATH="$HIVE_HOME/lib/*:$HADOOP_CLASSPATH"
   
   # 处理 log4j 包重复问题
   mv ~/opt/hive-3.1.3/lib/log4j-slf4j-impl-2.24.3.jar ~/opt/hive-3.1.3/lib/log4j-slf4j-impl-2.24.3.jar.bak
   ```

   

2. core-site.xml

   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <?xml-stylesheet type="text/xsl" href="configuration.xsl"?>
   <!--
     Licensed under the Apache License, Version 2.0 (the "License");
     you may not use this file except in compliance with the License.
     You may obtain a copy of the License at
   
       http://www.apache.org/licenses/LICENSE-2.0
   
     Unless required by applicable law or agreed to in writing, software
     distributed under the License is distributed on an "AS IS" BASIS,
     WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
     See the License for the specific language governing permissions and
     limitations under the License. See accompanying LICENSE file.
   -->
   
   <!-- Put site-specific property overrides in this file. -->
   
   <configuration>
       <property>
          <name>hadoop.tmp.dir</name>
          <value>file:///home/hwadee/data/hadoop/hdfs/tmp</value>
       </property>
       <property>
           <name>fs.defaultFS</name>
           <value>hdfs://hwadee01</value>
       </property>
   
   
       <!-- 配置代理访问用户 -->
       <!-- 配置所有节点上，HiveServer2启动用户hwadee作为代理用户 -->
       <property>
           <name>hadoop.proxyuser.hwadee.hosts</name>
           <value>*</value>
       </property>
   
       <!-- 配置HiveServer2启动用户hwadee代理的组为任意组 -->
       <property>
           <name>hadoop.proxyuser.hwadee.groups</name>
           <value>*</value>
       </property>
   
       <!-- 配置HiveServer2启动用户hwadee代理的用户为任意用户 -->
       <property>
           <name>hadoop.proxyuser.hwadee.users</name>
           <value>*</value>
       </property>
   
   </configuration>
   ```

   

3. 启动 Hadoop，并在 HDFS 创建 `/tmp` and `/user/hive/warehouse`

   ```sh
   cd $HADOOP_HOME
   bin/hadoop fs -mkdir       /tmp
   bin/hadoop fs -mkdir  -p   /user/hive/warehouse
   bin/hadoop fs -chmod g+w   /tmp
   bin/hadoop fs -chmod g+w   /user/hive/warehouse
   ```

   

4. 启动 Hive 【metadata、hiveserver2】

   ```sh
   cd /home/hwadee/opt/hive-3.1.3
   
   
   nohup ./bin/hive --service metastore > logs/metastore.log 2>&1 &
   
   # 等待几秒后检查
   sleep 3
   tail -f logs/metastore.log
   
   
   # 启动 HiveServer2
   nohup ./bin/hive --service hiveserver2 > logs/hiveserver2.log 2>&1 &
   
   # 等待服务启动
   sleep 5
   
   # 测试连接
   ./bin/beeline -u jdbc:hive2://hwadee01:10000 -n hwadee
   ```

   

   ```sh
   $ cd $HIVE_HOME
   $ vim sbin/hive-service.sh
   #!/bin/bash
    
   # ==============================================================================
   # Hive 服务启停脚本 (hive-service.sh)
   # 适用于 Hive 4.0.0，安装目录: /home/hwadee/opt/hive-3.1.3
   # 功能: 一键启动/停止 Hive Metastore 和 HiveServer2 服务
   # ==============================================================================
    
   # --- 基础配置 ---
   HIVE_HOME="/home/hwadee/opt/hive-3.1.3"
   HIVE_CONF_DIR="${HIVE_HOME}/conf"
    
   # 检查 Hive 安装目录是否存在
   if [ ! -d "${HIVE_HOME}" ]; then
     echo "错误：Hive 安装目录 ${HIVE_HOME} 不存在。请检查脚本或你的安装。"
     exit 1
   fi
    
   # --- 函数定义 ---
    
   # 打印分隔线
   print_separator() {
     echo "------------------------------------------------------------"
   }
    
   # 检查进程是否运行
   # 参数: $1 - 进程名 (例如: RunJar)
   # 参数: $2 - 用于识别的关键字 (例如: hive.metastore)
   check_process() {
     local PROCESS_NAME=$1
     local KEYWORD=$2
     # 使用 pgrep 查找进程，并通过 grep 过滤特定关键字，避免匹配到脚本自身
     pgrep -f "${PROCESS_NAME}" | xargs -I{} ps -p {} -o command= | grep -w "${KEYWORD}" > /dev/null 2>&1
   }
    
   # 启动服务
   start_service() {
     local SERVICE_NAME=$1
     local CLASS_NAME=$2
     local LOG_FILE="${HIVE_HOME}/logs/${SERVICE_NAME}.log"
     
     echo "正在启动 Hive ${SERVICE_NAME}..."
     
     # 创建 logs 目录（如果不存在）
     mkdir -p "${HIVE_HOME}/logs"
    
     # 使用 nohup 在后台启动服务，并将日志输出到文件
     nohup ${HIVE_HOME}/bin/hive --service ${SERVICE_NAME} > "${LOG_FILE}" 2>&1 &
     
     # 记录进程ID
     echo $! > "${HIVE_HOME}/${SERVICE_NAME}.pid"
     
     # 等待服务启动
     sleep 5
     
     # 验证服务是否成功启动
     if check_process "java" "${CLASS_NAME}"; then
       echo "成功：Hive ${SERVICE_NAME} 已启动。"
       echo "日志文件: ${LOG_FILE}"
     else
       echo "失败：Hive ${SERVICE_NAME} 启动失败。请查看日志: ${LOG_FILE}"
     fi
     print_separator
   }
    
   # 停止服务
   stop_service() {
     local SERVICE_NAME=$1
     local CLASS_NAME=$2
     local PID_FILE="${HIVE_HOME}/${SERVICE_NAME}.pid"
     
     echo "正在停止 Hive ${SERVICE_NAME}..."
    
     # 尝试通过 PID 文件停止
     if [ -f "${PID_FILE}" ]; then
       local PID=$(cat "${PID_FILE}")
       if check_process "java" "${CLASS_NAME}"; then
         kill "${PID}" > /dev/null 2>&1
         sleep 3
         if ! check_process "java" "${CLASS_NAME}"; then
           echo "成功：Hive ${SERVICE_NAME} (PID: ${PID}) 已停止。"
           rm -f "${PID_FILE}"
         else
           echo "警告：无法正常停止 ${SERVICE_NAME} (PID: ${PID})，将尝试强制停止。"
           kill -9 "${PID}" > /dev/null 2>&1
           rm -f "${PID_FILE}"
           echo "Hive ${SERVICE_NAME} (PID: ${PID}) 已强制停止。"
         fi
       else
         echo "警告：${SERVICE_NAME} 进程不存在，但 PID 文件存在。已清理 PID 文件。"
         rm -f "${PID_FILE}"
       fi
     else
       # 如果 PID 文件不存在，尝试通过关键字查找并停止
       if check_process "java" "${CLASS_NAME}"; then
         local PID=$(pgrep -f "java.*${CLASS_NAME}")
         kill "${PID}" > /dev/null 2>&1
         sleep 3
         echo "成功：Hive ${SERVICE_NAME} (PID: ${PID}) 已停止。"
       else
         echo "信息：Hive ${SERVICE_NAME} 未运行或已停止。"
       fi
     fi
     print_separator
   }
    
   # --- 主程序 ---
    
   # 检查传入的参数
   if [ $# -ne 1 ]; then
     echo "用法: $0 {start|stop|restart|status}"
     echo "  start   - 启动 Hive Metastore 和 HiveServer2"
     echo "  stop    - 停止 Hive Metastore 和 HiveServer2"
     echo "  restart - 重启 Hive Metastore 和 HiveServer2"
     echo "  status  - 查看 Hive Metastore 和 HiveServer2 的运行状态"
     exit 1
   fi
    
   COMMAND=$1
    
   case "${COMMAND}" in
     start)
       print_separator
       start_service "metastore" "org.apache.hadoop.hive.metastore.HiveMetaStore"
       start_service "hiveserver2" "org.apache.hive.service.server.HiveServer2"
       ;;
     stop)
       print_separator
       stop_service "hiveserver2" "org.apache.hive.service.server.HiveServer2"
       stop_service "metastore" "org.apache.hadoop.hive.metastore.HiveMetaStore"
       ;;
     restart)
       print_separator
       echo "正在重启 Hive 服务..."
       $0 stop
       $0 start
       ;;
     status)
       print_separator
       echo "Hive 服务运行状态:"
       if check_process "java" "org.apache.hadoop.hive.metastore.HiveMetaStore"; then
         echo "  [运行中] Hive Metastore"
       else
         echo "  [已停止] Hive Metastore"
       fi
       if check_process "java" "org.apache.hive.service.server.HiveServer2"; then
         echo "  [运行中] HiveServer2"
       else
         echo "  [已停止] HiveServer2"
       fi
       print_separator
       ;;
     *)
       echo "无效的命令: ${COMMAND}"
       echo "用法: $0 {start|stop|restart|status}"
       exit 1
       ;;
   esac
    
   exit 0
   
   $ chmod u+x sbin/hive-service.sh
   $ sbin/hive-service.sh start
   $ jps
   10736 DataNode
   11187 ResourceManager
   10595 NameNode
   12115 RunJar
   12276 Jps
   11336 NodeManager
   10985 SecondaryNameNode
   11897 RunJar
   10188 Master
   10380 Worker
   11725 RunJar
   $ ps aux | grep hive
   $ netstat -tlnp | grep 10000
   (Not all processes could be identified, non-owned process info
    will not be shown, you would have to be root to see it all.)
   tcp6       0      0 192.168.65.252:10000    :::*                    LISTEN      11897/java 
   ```

   

5. 集成测试

   ```sh
   # 在开始数仓设计前，先确认 Hive 环境是否正常工作。Hive 3.1.3 开始支持更好的事务功能，但增、删、改操作通常需要配置事务支持，否则主要以查询和追加写入为主。基础的“增删改查”对应 Hive 中的 DML 和 DQL 操作。
   # 数据库与表操作（查、增、删）
   # 查看所有数据库
   SHOW DATABASES;
   
   # 创建数据库	
   CREATE DATABASE IF NOT EXISTS test_db;
   USE test_db;
   
   # 创建内部表
   CREATE TABLE IF NOT EXISTS employee (
       id INT,
       name STRING,
       age INT,
       city STRING
   )
   ROW FORMAT DELIMITED
   FIELDS TERMINATED BY '\t'
   STORED AS TEXTFILE;
   
   # 删除表
   DROP TABLE IF EXISTS employee;
   
   # 查看表结构
   DESC employee;
   
   # 在 Hive 中，修改数据通常通过 INSERT、UPDATE 和 DELETE 实现，但需要注意事务支持需要开启（默认不开启）。
   # 加载数据（增）：
   # 将本地文件加载到表中（最常用方式）。
   LOAD DATA LOCAL INPATH '/path/to/employee_data.txt' OVERWRITE INTO TABLE employee;
   # 将 HDFS 文件加载到表中（最常用方式）。
   LOAD DATA LOCAL INPATH '/data/hive/load/employee_data.txt' OVERWRITE INTO TABLE employee;
   
   # 插入单条数据
   INSERT INTO employee VALUES (1, 'Alice', 30, 'New York'), (2, 'Bob', 25, 'Los Angeles');
   
   # 更新数据 [需要添加事务的配置]
   UPDATE employee SET age = 31 WHERE id = 1;
   
   # 删除数据 [需要添加事务的配置]
   DELETE FROM employee WHERE id = 2;
   
   # 查询数据
   SELECT * FROM employee;
   
   ```

   

6. 




#### 6、数据仓库设计：分层架构案例

在大数据场景下，Hive 数仓通常采用 **ODS-DWD-DWS-ADS** 分层架构，以应对数据的逐步清洗、聚合和应用需求。以下是一个电商场景的案例设计。

##### 1、生成演示数据

###### 1. 使用 Python 生成 2000 条订单数据

```python
import random
import pandas as pd
from datetime import datetime, timedelta

# 设置种子保证可复现
random.seed(42)

# 生成2000条订单数据
num_orders = 2000
orders = []

# 用户ID池（100个用户）
user_ids = [f'U{str(i).zfill(4)}' for i in range(1, 101)]
# 商品ID池（50个商品）
product_ids = [f'P{str(i).zfill(4)}' for i in range(1, 51)]
# 城市列表
cities = ['北京', '上海', '广州', '深圳', '杭州', '成都', '武汉', '南京', '西安', '重庆']

# 生成2024年1月1日到2024年12月31日的数据
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

for i in range(num_orders):
    # 随机生成订单ID
    order_id = f'O{str(i+1).zfill(6)}'
    
    # 随机选择用户、商品
    user_id = random.choice(user_ids)
    product_id = random.choice(product_ids)
    
    # 金额：10-5000元，保留2位小数
    amount = round(random.uniform(10, 5000), 2)
    
    # 随机生成时间（分布在2024年全年）
    days_diff = (end_date - start_date).days
    random_days = random.randint(0, days_diff)
    random_time = start_date + timedelta(days=random_days, 
                                         hours=random.randint(0, 23),
                                         minutes=random.randint(0, 59))
    order_time = random_time.strftime('%Y-%m-%d %H:%M:%S')
    
    # 城市（部分用户有固定城市，增加真实性）
    city = random.choice(cities)
    
    orders.append({
        'order_id': order_id,
        'user_id': user_id,
        'product_id': product_id,
        'amount': amount,
        'order_time': order_time,
        'city': city
    })

# 保存为CSV文件
df = pd.DataFrame(orders)
df.to_csv('localstorage/ods_order_data.csv', index=False, encoding='utf-8')

print(f"已生成 {len(orders)} 条订单数据")
print("前5条数据预览：")
print(df.head())
print("\n数据统计信息：")
print(f"总订单数: {len(df)}")
print(f"用户数: {df['user_id'].nunique()}")
print(f"商品数: {df['product_id'].nunique()}")
print(f"金额范围: {df['amount'].min():.2f} - {df['amount'].max():.2f}")
print(f"日期范围: {df['order_time'].min()} 到 {df['order_time'].max()}")
```



###### 2. 生成的数据示例（CSV格式）



```csv
order_id,user_id,product_id,amount,order_time,city
O000001,U0042,P0023,127.45,2024-03-15 14:32:18,北京
O000002,U0078,P0035,2567.80,2024-07-22 09:15:42,上海
O000003,U0012,P0017,89.90,2024-01-05 18:43:26,广州
O000004,U0056,P0048,3421.50,2024-09-10 11:20:35,深圳
O000005,U0034,P0009,456.30,2024-05-18 22:05:14,杭州
...（共2000行）
```



##### 2、完整的数据导入与验证流程

###### 步骤1：准备数据文件

将生成的 `ods_order_data.csv` 上传到 HDFS：



```bash
# 创建HDFS目录
hdfs dfs -mkdir -p /data/hive/load

# 上传数据文件
hdfs dfs -put ods_order_data.csv /data/hive/load/

# 验证文件是否上传成功
hdfs dfs -ls /data/hive/load/
hdfs dfs -head /data/hive/load/ods_order_data.csv
```



###### 步骤2：创建ODS层表并导入数据

（原始数据层）保持数据原貌，不做修改。

```sql
-- 1. 创建数据库
CREATE DATABASE IF NOT EXISTS retail_warehouse;
USE retail_warehouse;

-- 2. 创建ODS层订单表（原始数据）
DROP TABLE IF EXISTS ods_order;
CREATE TABLE ods_order (
    order_id STRING COMMENT '订单ID',
    user_id STRING COMMENT '用户ID',
    product_id STRING COMMENT '商品ID',
    amount DOUBLE COMMENT '订单金额',
    order_time STRING COMMENT '下单时间',
    city STRING COMMENT '城市'
)
COMMENT 'ODS层-订单原始数据'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

-- 3. 加载数据到ODS表
LOAD DATA INPATH '/data/hive/load/ods_order_data.csv' 
OVERWRITE INTO TABLE ods_order;

-- 4. 验证数据加载
SELECT COUNT(*) AS total_orders FROM ods_order;
SELECT * FROM ods_order LIMIT 10;
```



###### 步骤3：创建DWD层（数据清洗）

（明细数据层）对 ODS 层进行清洗（去重、空值处理）、格式转换（如时间格式标准化）。

```sql
-- 1. 创建DWD层表（使用ORC格式提高性能）
DROP TABLE IF EXISTS dwd_order;
CREATE TABLE dwd_order (
    order_id STRING COMMENT '订单ID',
    user_id STRING COMMENT '用户ID',
    product_id STRING COMMENT '商品ID',
    amount DOUBLE COMMENT '订单金额',
    order_date DATE COMMENT '订单日期',
    order_hour INT COMMENT '下单小时',
    city STRING COMMENT '城市',
    year_month STRING COMMENT '年月分区'
)
COMMENT 'DWD层-订单明细数据'
-- PARTITIONED BY (dt STRING COMMENT '数据日期分区')【可能因为日期过多，分区数过多导致执行失败，自选】
STORED AS ORC
TBLPROPERTIES ('orc.compress'='SNAPPY');

-- 2. 设置动态分区 -> 在 hive-site.xml 中配置
SET hive.exec.dynamic.partition = true;
SET hive.exec.dynamic.partition.mode = nonstrict;
SET hive.exec.max.dynamic.partitions = 1000;

-- 3. 清洗数据并插入DWD层
INSERT OVERWRITE TABLE dwd_order -- PARTITION(dt)
SELECT 
    order_id,
    user_id,
    product_id,
    amount,
    TO_DATE(order_time) AS order_date,
    HOUR(order_time) AS order_hour,
    city,
    DATE_FORMAT(TO_DATE(order_time), 'yyyy-MM') AS year_month,
    -- DATE_FORMAT(TO_DATE(order_time), 'yyyy-MM-dd') AS dt
FROM ods_order
WHERE order_id IS NOT NULL 
  AND user_id IS NOT NULL 
  AND amount > 0
  AND order_time IS NOT NULL;

-- 4. 验证DWD层数据
SELECT COUNT(*) AS dwd_count FROM dwd_order;
-- SHOW PARTITIONS dwd_order;
SELECT * FROM dwd_order LIMIT 10;
```



###### 步骤4：创建DWS层（每日汇总）

（汇总数据层）按天或用户维度聚合数据，用于复用计算。

```sql
-- 1. 创建DWS层日汇总表
DROP TABLE IF EXISTS dws_daily_sales;
CREATE TABLE dws_daily_sales (
    order_date DATE COMMENT '订单日期',
    total_amount DOUBLE COMMENT '每日总销售额',
    order_count BIGINT COMMENT '每日订单数',
    avg_amount DOUBLE COMMENT '平均订单金额',
    user_count BIGINT COMMENT '下单用户数',
    max_amount DOUBLE COMMENT '最大订单金额',
    min_amount DOUBLE COMMENT '最小订单金额'
)
COMMENT 'DWS层-每日销售汇总'
STORED AS ORC
TBLPROPERTIES ('orc.compress'='SNAPPY');

-- 2. 聚合数据到DWS层
INSERT OVERWRITE TABLE dws_daily_sales
SELECT 
    order_date,
    SUM(amount) AS total_amount,
    COUNT(order_id) AS order_count,
    AVG(amount) AS avg_amount,
    COUNT(DISTINCT user_id) AS user_count,
    MAX(amount) AS max_amount,
    MIN(amount) AS min_amount
FROM dwd_order
GROUP BY order_date
ORDER BY order_date;

-- 3. 查看DWS层数据（前10天）
SELECT * FROM dws_daily_sales ORDER BY order_date LIMIT 10;
```



###### 步骤5：创建ADS层（用户行为分析）

（应用数据层）面向具体报表或业务需求提供数据。

```sql
-- 1. 创建ADS层用户汇总表
DROP TABLE IF EXISTS ads_user_summary;
CREATE TABLE ads_user_summary (
    user_id STRING COMMENT '用户ID',
    total_orders BIGINT COMMENT '总订单数',
    total_spent DOUBLE COMMENT '总消费金额',
    avg_order_amount DOUBLE COMMENT '平均订单金额',
    max_order_amount DOUBLE COMMENT '最大订单金额',
    first_order_date DATE COMMENT '首单日期',
    last_order_date DATE COMMENT '最近订单日期',
    active_days INT COMMENT '活跃天数',
    city STRING COMMENT '主要城市'
)
COMMENT 'ADS层-用户行为汇总'
STORED AS ORC
TBLPROPERTIES ('orc.compress'='SNAPPY');

-- 2. 计算用户汇总数据
-- 第1步：创建临时表
CREATE TEMPORARY TABLE tmp_user_top_city AS
SELECT 
    user_id,
    city,
    ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY COUNT(*) DESC) AS rn
FROM dwd_order
GROUP BY user_id, city;

-- 第2步：插入数据到目标表
INSERT OVERWRITE TABLE ads_user_summary
SELECT 
    t1.user_id,
    COUNT(t1.order_id) AS total_orders,
    SUM(t1.amount) AS total_spent,
    AVG(t1.amount) AS avg_order_amount,
    MAX(t1.amount) AS max_order_amount,
    MIN(t1.order_date) AS first_order_date,
    MAX(t1.order_date) AS last_order_date,
    COUNT(DISTINCT t1.order_date) AS active_days,
    t2.city
FROM dwd_order t1
LEFT JOIN (
    SELECT user_id, city
    FROM tmp_user_top_city
    WHERE rn = 1
) t2 ON t1.user_id = t2.user_id
GROUP BY t1.user_id, t2.city
ORDER BY total_spent DESC;

-- 第3步：删除临时表（使用 DROP TABLE，不加 TEMPORARY 关键字）
DROP TABLE tmp_user_top_city;

-- 3. 查看用户排行
SELECT 
    user_id,
    total_orders,
    total_spent,
    avg_order_amount,
    active_days
FROM ads_user_summary 
WHERE total_spent > 1000
ORDER BY total_spent DESC 
LIMIT 20;
```



##### 3、数据查询与分析示例

###### 1. 基础统计查询



```sql
-- 查看整体数据概览
SELECT 
    '总订单数' AS metric, 
    COUNT(*) AS value 
FROM ods_order
UNION ALL
SELECT '总用户数', COUNT(DISTINCT user_id) FROM ods_order
UNION ALL
SELECT '总商品数', COUNT(DISTINCT product_id) FROM ods_order
UNION ALL
SELECT '总销售额', ROUND(SUM(amount), 2) FROM ods_order
UNION ALL
SELECT '平均订单金额', ROUND(AVG(amount), 2) FROM ods_order
UNION ALL
SELECT '最大订单金额', ROUND(MAX(amount), 2) FROM ods_order;
```



###### 2. 月度趋势分析



```sql
-- 按月统计销售趋势
SELECT 
    DATE_FORMAT(order_date, 'yyyy-MM') AS month,
    COUNT(order_id) AS order_count,
    ROUND(SUM(amount), 2) AS total_sales,
    ROUND(AVG(amount), 2) AS avg_order,
    COUNT(DISTINCT user_id) AS active_users
FROM dwd_order
GROUP BY DATE_FORMAT(order_date, 'yyyy-MM')
ORDER BY month;
```



###### 3. 城市维度分析



```sql
-- 各城市销售表现
SELECT 
    city,
    COUNT(order_id) AS order_count,
    ROUND(SUM(amount), 2) AS total_sales,
    ROUND(AVG(amount), 2) AS avg_order,
    COUNT(DISTINCT user_id) AS user_count
FROM dwd_order
GROUP BY city
ORDER BY total_sales DESC;
```



###### 4. 用户RFM分析（简单版）



```sql
-- 用户活跃度分类
WITH user_metrics AS (
    SELECT 
        user_id,
        COUNT(order_id) AS order_count,
        SUM(amount) AS total_spent,
        DATEDIFF('2024-12-31', MAX(order_date)) AS recency_days
    FROM dwd_order
    GROUP BY user_id
)
SELECT 
    CASE 
        WHEN order_count >= 10 AND total_spent >= 5000 THEN '高价值用户'
        WHEN order_count >= 5 AND total_spent >= 1000 THEN '中价值用户'
        WHEN order_count >= 1 THEN '普通用户'
        ELSE '待激活用户'
    END AS user_segment,
    COUNT(*) AS user_count,
    ROUND(AVG(total_spent), 2) AS avg_spent,
    ROUND(AVG(order_count), 1) AS avg_orders
FROM user_metrics
GROUP BY 
    CASE 
        WHEN order_count >= 10 AND total_spent >= 5000 THEN '高价值用户'
        WHEN order_count >= 5 AND total_spent >= 1000 THEN '中价值用户'
        WHEN order_count >= 1 THEN '普通用户'
        ELSE '待激活用户'
    END
ORDER BY avg_spent DESC;
```



##### 4、性能优化验证



```sql
-- 1. 对比查询性能（TEXTFILE vs ORC）
-- 查看执行计划
EXPLAIN 
SELECT COUNT(*), SUM(amount) FROM ods_order WHERE city = '北京';

EXPLAIN 
SELECT COUNT(*), SUM(amount) FROM dwd_order WHERE city = '北京';

-- 2. 分区裁剪验证
-- 只查询特定月份数据，验证分区裁剪效果
EXPLAIN 
SELECT * FROM dwd_order WHERE dt >= '2024-06-01' AND dt <= '2024-06-30';

-- 3. 查看表统计信息
ANALYZE TABLE ods_order COMPUTE STATISTICS;
ANALYZE TABLE dwd_order COMPUTE STATISTICS FOR COLUMNS;

DESCRIBE FORMATTED ods_order;
DESCRIBE FORMATTED dwd_order;
```



##### 5、完整执行脚本

将以上所有SQL保存为一个文件 `warehouse_build.sql`，然后批量执行：



```bash
# 执行完整数仓构建脚本
hive -f warehouse_build.sql

# 或者在Hive CLI中逐条执行
hive
source /path/to/warehouse_build.sql;
```



##### 6、预期结果示例

执行完所有步骤后，你应该能看到类似这样的结果：

| 层级 | 表名             | 记录数 | 存储格式   | 压缩比 |
| :--- | :--------------- | :----- | :--------- | :----- |
| ODS  | ods_order        | 2,000  | TEXTFILE   | 1x     |
| DWD  | dwd_order        | 2,000  | ORC+SNAPPY | ~3x    |
| DWS  | dws_daily_sales  | 365    | ORC+SNAPPY | ~5x    |
| ADS  | ads_user_summary | 100    | ORC+SNAPPY | ~4x    |

###### 关键验证指标：

- ✅ ODS层原始数据 2000 条完整导入
- ✅ DWD层数据清洗后保留 2000 条（无异常数据）
- ✅ DWS层生成 365 天的日汇总数据
- ✅ ADS层生成 100 个用户的完整画像
- ✅ 分区、分桶、压缩机制正常工作
- ✅ 查询性能得到显著提升

### 7、Docker

#### 1、安装 Docker

```sh
# 1、卸载旧版本
# ubuntu下自带了docker的库，不需要添加新的源。
# 但是ubuntu自带的docker版本太低，需要先卸载旧的再安装新的(一般都没有docker，所以该步骤可以不用执行)
sudo apt remove docker docker-engine docker.io containerd runc docker-compose


# 2、添加 Docker 官方 GPG 密钥
# 创建 keyrings 目录
sudo mkdir -p /etc/apt/keyrings

# 下载并安装 Docker 官方 GPG 密钥
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# 设置密钥权限
sudo chmod a+r /etc/apt/keyrings/docker.gpg

# 3. 添加 Docker APT 仓库
# 使用阿里云镜像源
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://mirrors.aliyun.com/docker-ce/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
  
# 等同于
# sudo add-apt-repository "deb [arch=amd64] https://mirrors.aliyun.com/docker-ce/linux/ubuntu $(lsb_release -cs) stable"


# 更新 APT 仓库
sudo apt update

# 4、安装 Docker
# 安装必要工具（证书、下载、加密）
sudo apt install -y ca-certificates curl gnupg lsb-release
sudo apt -y install apt-transport-https ca-certificates curl software-properties-common

# 安装最新稳定版（含 Compose 插件、docker-compose 工具）
sudo apt install -y \
  docker-ce \
  docker-ce-cli \
  containerd.io \
  docker-buildx-plugin \
  docker-compose-plugin \
  docker-compose
  

# 5、配置 Docker
# 配置国内镜像
# 编辑docker配置文件vi /etc/docker/daemon.json，加入国内主流镜像源，wq保存退出
sudo vim /etc/docker/daemon.json
{
  "registry-mirrors": [
    "https://docker.m.daocloud.io",
    "https://k83cgmgu.mirror.aliyuncs.com",
    "https://6kx4zyno.mirror.aliyuncs.com",
    "https://docker.mirrors.ustc.edu.cn",
    "https://04377491cb9d4b338d981991a9978a0c.mirror.swr.myhuaweicloud.com",
    "https://mirror.baidubce.com"
  ]
}

# 或者
sudo tee /etc/docker/daemon.json <<-'EOF'
{
  "registry-mirrors": [
    "https://docker.m.daocloud.io",
    "https://k83cgmgu.mirror.aliyuncs.com",
    "https://6kx4zyno.mirror.aliyuncs.com",
    "https://docker.mirrors.ustc.edu.cn",
    "https://04377491cb9d4b338d981991a9978a0c.mirror.swr.myhuaweicloud.com",
    "https://mirror.baidubce.com"
  ]
}
EOF

# 设置并启动服务
# 配置生效
sudo systemctl daemon-reload

# 启动 Docker 服务
sudo systemctl start docker

# 设置开机自启动
sudo systemctl enable docker

# 查看状态
sudo systemctl status docker


# 6、测试 Docker 服务
sudo docker run hello-world
# Unable to find image 'hello-world:latest' locally
# latest: Pulling from library/hello-world
# 4f55086f7dd0: Pull complete 
# d5e71e642bf5: Download complete 
# Digest: sha256:c3cbe1cc1aa588a64951ac6286e0df7b27fe2e6324b1001c619bb358770c0178
# Status: Downloaded newer image for hello-world:latest
# 
# Hello from Docker!
# This message shows that your installation appears to be working correctly.
# 
# To generate this message, Docker took the following steps:
#  1. The Docker client contacted the Docker daemon.
#  2. The Docker daemon pulled the "hello-world" image from the Docker Hub.
#     (amd64)
#  3. The Docker daemon created a new container from that image which runs the
#     executable that produces the output you are currently reading.
#  4. The Docker daemon streamed that output to the Docker client, which sent it
#     to your terminal.
# 
# To try something more ambitious, you can run an Ubuntu container with:
#  $ docker run -it ubuntu bash
# 
# Share images, automate workflows, and more with a free Docker ID:
#  https://hub.docker.com/
# 
# For more examples and ideas, visit:
#  https://docs.docker.com/get-started/
```

#### 2、使用 Docker

### 8、OpenGauss

#### 1、Docker 安装

```sh
# 拉去镜像
$ sudo docker pull opengauss/opengauss:6.0.0 # # 可以更换为官网镜像其他版本/latest
# 查看镜像
$ sudo docker images
# 启动 OpenGauss 镜像
# 启动参数：
# --name opengauss：为容器命名为opengauss
# --privileged=true: 授予容器特权模式
# -d: 以后台模式运行容器
# -p 8888:5432: 将容器的5432端口映射到宿主机的8888端口
# -e GS_PASSWORD=YourPassoword：数据库用户密码
$ docker run --name opengauss --privileged=true -d -e GS_PASSWORD=Root@2026 -p 8888:5432 opengauss/opengauss:6.0.0
# 查看容器
$ sudo docker compose ps
# 进入 opengauss 容器
$ sudo docker exec -it opengauss /bin/bash

```

（可选）进入 opengauss 镜像后可以进行一些基本配置，例如添加用户、安装 JDK和Python

```sh
# 创建数据库用户、用户组
groupadd -g 1001 dbgrp
# 可能会报错，因为 omm 已存在，忽略即可
useradd -u 1001 omm -g dbgrp

# yum安装python3、jdk相关组件
yum install -y java-1.8.0* --nogpgcheck
yum install -y python3
java -version
python3 -V

# 配置库
echo '/usr/local/opengauss/lib' | sudo tee -a /etc/ld.so.conf
sudo ldconfig

# passwd 是 Linux 修改系统用户密码的工具，安装才能执行改密命令；
sudo yum install -y passwd

#修改密码 Root@2026
passwd omm

# 运行visudo，找到Allow root to run any commands anywhere段落，下方添加，wq保存退出
visudo
# 添加内容 omm ALL=(ALL) ALL

#omm用户登录数据库
su omm

# gaussdb 为测试用户，可以切换为 omm 管理用户，密码相同
sudo LD_LIBRARY_PATH=/usr/local/opengauss/lib /usr/local/opengauss/bin/gsql -d postgres -U gaussdb -p 5432 -W Root@2026

```



#### 2、Docker Compose 安装

（1）创建项目目录

```sh
mkdir -p /opt/docker/OpenGauss
```



（2）编写配置文件 docker-compose.yml

```yaml
$ cd /opt/docker/OpenGauss
$ sudo vim docker-compose.yml
services:
  opengauss:
    image: registry.cn-hangzhou.aliyuncs.com/qiluo-images/opengauss:latest # 可以更换为官网镜像
    container_name: OpenGauss
    environment:
      - GS_PASSWORD=Root@2026
    ports:
      - "5432:5432"
    volumes:
      - /etc/localtime:/etc/localtime
      - /data/OpenGauss:/var/lib/opengauss
    restart: always
    privileged: true
    user: root
```

（3）创建并执行

```sh
$ sudo docker compose up -d
# 查看容器是否创建
$ sudo docker compose ps
# 进入 opengauss 容器
$ sudo docker exec -it OpenGauss /bin/bash
```

（3）进入 OpenGauss 并配置【操作和 Docker 中安装配置一致】
